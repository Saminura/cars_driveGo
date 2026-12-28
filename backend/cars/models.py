from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Car(models.Model):
    TRANSMISSIONS = [('Автомат','Автомат'),('Механика','Механика')]
    FUEL_TYPES = [('Бензин','Бензин'),('Дизель','Дизель'),('Гибрид','Гибрид'),('Электро','Электро')]
    BODY_TYPES = [('Седан','Седан'),('Внедорожник','Внедорожник'),('Купе','Купе'),('Хэтчбек','Хэтчбек')]
    brand = models.CharField('Марка', max_length=80)
    model = models.CharField('Модель', max_length=100)
    year = models.PositiveIntegerField('Год выпуска', validators=[MinValueValidator(1990), MaxValueValidator(2035)])
    price_per_day = models.PositiveIntegerField('Цена за сутки')
    transmission = models.CharField('Коробка передач', max_length=30, choices=TRANSMISSIONS)
    fuel_type = models.CharField('Тип топлива', max_length=30, choices=FUEL_TYPES)
    body_type = models.CharField('Тип автомобиля', max_length=30, choices=BODY_TYPES)
    seats = models.PositiveSmallIntegerField('Количество мест', default=5)
    description = models.TextField('Описание', blank=True)
    image_url = models.URLField('Ссылка на фотографию', blank=True)
    image = models.ImageField('Фотография', upload_to='cars/', blank=True, null=True)
    is_available = models.BooleanField('Доступен для аренды', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['price_per_day', 'brand']
    def __str__(self): return f'{self.brand} {self.model} ({self.year})'
    @property
    def photo(self): return self.image.url if self.image else self.image_url

class Booking(models.Model):
    customer_name = models.CharField('Имя клиента', max_length=120)
    phone = models.CharField('Номер телефона', max_length=30)
    car = models.ForeignKey(Car, on_delete=models.PROTECT, related_name='bookings', verbose_name='Автомобиль')
    start_date = models.DateField('Дата начала аренды')
    end_date = models.DateField('Дата окончания аренды')
    created_at = models.DateTimeField('Дата создания заявки', auto_now_add=True)
    class Meta: ordering = ['-created_at']
    def __str__(self): return f'{self.customer_name} — {self.car}'
