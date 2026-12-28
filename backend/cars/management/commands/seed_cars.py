from django.core.management.base import BaseCommand
from cars.models import Car
DATA = [
('Toyota','Camry',2023,4500,'Автомат','Бензин','Седан',5,'Комфортный бизнес-седан для города и дальних поездок.','https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=1200'),
('Mercedes-Benz','E-Class',2023,8500,'Автомат','Бензин','Седан',5,'Элегантный премиальный седан с высоким уровнем комфорта.','https://images.unsplash.com/photo-1618843479313-40f8afb4b4d8?w=1200'),
('BMW','5 Series',2022,8000,'Автомат','Бензин','Седан',5,'Динамика, точное управление и современный интерьер.','https://images.unsplash.com/photo-1555215695-3004980ad54e?w=1200'),
('Hyundai','Sonata',2023,4000,'Автомат','Бензин','Седан',5,'Стильный и практичный автомобиль на каждый день.','https://images.unsplash.com/photo-1632640121754-1c4fdd5f7b7a?w=1200'),
('Kia','K5',2022,4000,'Автомат','Бензин','Седан',5,'Современный дизайн и комфортная поездка.','https://images.unsplash.com/photo-1617469767053-d3b523a0b982?w=1200'),
('Lexus','RX',2023,9500,'Автомат','Гибрид','Внедорожник',5,'Премиальный кроссовер с плавным ходом и просторным салоном.','https://images.unsplash.com/photo-1519641471654-76ce0107ad1b?w=1200'),
('Toyota','Land Cruiser',2022,12000,'Автомат','Дизель','Внедорожник',7,'Мощный внедорожник для путешествий и сложных маршрутов.','https://images.unsplash.com/photo-1519641471654-76ce0107ad1b?w=1200'),
('Honda','Accord',2021,4200,'Автомат','Бензин','Седан',5,'Надёжный седан с просторным салоном.','https://images.unsplash.com/photo-1594070319944-7c0cbebb6f58?w=1200'),
('Porsche','911 Carrera',2023,18000,'Автомат','Бензин','Купе',2,'Спортивный характер и незабываемые впечатления.','https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=1200'),
('Mercedes-Benz','S-Class',2024,16000,'Автомат','Бензин','Седан',5,'Флагманский комфорт и технологии представительского класса.','https://images.unsplash.com/photo-1563720223185-11003d516935?w=1200'),
]
class Command(BaseCommand):
    help = 'Добавляет демонстрационные автомобили DRIVEGO'
    def handle(self, *args, **kwargs):
        for row in DATA:
            brand, model, year, price, trans, fuel, body, seats, desc, url = row
            Car.objects.update_or_create(brand=brand, model=model, defaults={'year':year,'price_per_day':price,'transmission':trans,'fuel_type':fuel,'body_type':body,'seats':seats,'description':desc,'image_url':url,'is_available':True})
        self.stdout.write(self.style.SUCCESS(f'Готово: в каталоге {Car.objects.count()} автомобилей.'))
