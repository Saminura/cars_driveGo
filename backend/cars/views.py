from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Car, Booking
from .serializers import CarSerializer, BookingSerializer
class CarListView(generics.ListAPIView):
    serializer_class = CarSerializer
    def get_queryset(self):
        qs = Car.objects.filter(is_available=True)
        p = self.request.query_params
        if p.get('brand'): qs = qs.filter(brand__icontains=p['brand'])
        if p.get('body_type'): qs = qs.filter(body_type=p['body_type'])
        if p.get('transmission'): qs = qs.filter(transmission=p['transmission'])
        if p.get('min_price'): qs = qs.filter(price_per_day__gte=p['min_price'])
        if p.get('max_price'): qs = qs.filter(price_per_day__lte=p['max_price'])
        return qs
class CarDetailView(generics.RetrieveAPIView): queryset = Car.objects.all(); serializer_class = CarSerializer
class BookingCreateView(generics.CreateAPIView): queryset = Booking.objects.all(); serializer_class = BookingSerializer
class BrandListView(APIView):
    def get(self, request): return Response(list(Car.objects.values_list('brand', flat=True).distinct().order_by('brand')))
