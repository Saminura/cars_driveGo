from rest_framework import serializers
from .models import Car, Booking
from django.utils import timezone
class CarSerializer(serializers.ModelSerializer):
    photo = serializers.SerializerMethodField()
    class Meta:
        model = Car
        fields = ['id','brand','model','year','price_per_day','transmission','fuel_type','body_type','seats','description','photo','is_available']
    def get_photo(self, obj): return obj.photo or ''
class BookingSerializer(serializers.ModelSerializer):
    car_title = serializers.CharField(source='car.__str__', read_only=True)
    class Meta:
        model = Booking
        fields = ['id','customer_name','phone','car','car_title','start_date','end_date','created_at']
        read_only_fields = ['id','created_at']
    def validate(self, data):
        start, end = data.get('start_date'), data.get('end_date')
        if start and start < timezone.localdate(): raise serializers.ValidationError({'start_date':'Дата начала не может быть в прошлом.'})
        if start and end and end <= start: raise serializers.ValidationError({'end_date':'Дата окончания должна быть позже даты начала.'})
        car = data.get('car')
        if car and not car.is_available: raise serializers.ValidationError({'car':'Этот автомобиль сейчас недоступен.'})
        if car and start and end:
            conflict = Booking.objects.filter(car=car, start_date__lt=end, end_date__gt=start).exists()
            if conflict: raise serializers.ValidationError('На выбранные даты автомобиль уже забронирован.')
        return data
