# DRIVEGO — Fullstack car rental

Премиальный адаптивный сайт аренды автомобилей. Backend: Django + Django REST Framework + SQLite. Frontend: React + React Router DOM + Axios + обычный CSS.

## Структура

```text
DRIVEGO/
├── backend/
│   ├── config/                 # настройки Django и маршруты
│   ├── cars/                   # модели, API, сериализаторы, админка
│   ├── requirements.txt
│   └── manage.py
└── frontend/
    ├── src/
    │   ├── api/                # Axios
    │   ├── components/         # Navbar, Footer, CarCard
    │   ├── pages/              # Home, Catalog, CarDetail, Booking
    │   ├── App.jsx
    │   └── styles.css
    └── package.json
```

## Запуск на Linux / VS Code

Нужны Python 3.10+ и Node.js 18+.

### 1. Backend (терминал №1)

```bash
cd DRIVEGO/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations cars
python manage.py migrate
python manage.py seed_cars
python manage.py createsuperuser   # необязательно, для входа в админку
python manage.py runserver
```

Backend: http://127.0.0.1:8000/  
Админ-панель: http://127.0.0.1:8000/admin/  
API каталога: http://127.0.0.1:8000/api/cars/  
API бронирования: http://127.0.0.1:8000/api/bookings/

### 2. Frontend (терминал №2)

```bash
cd DRIVEGO/frontend
npm install
npm run dev
```

Frontend: http://localhost:5173/

## Возможности

- Главная страница DRIVEGO в цветовой системе Midnight Luxury.
- Каталог автомобилей, данные приходят из Django API.
- Фильтры по марке, цене, типу кузова и коробке передач.
- Страница подробной информации об автомобиле.
- Отправка заявок на бронирование с сохранением в SQLite.
- Проверка обязательных полей, дат и пересечения броней.
- Django Admin для управления автопарком и заявками.

## API

| Метод | Endpoint | Назначение |
|---|---|---|
| GET | `/api/cars/` | Список доступных автомобилей |
| GET | `/api/cars/?brand=Toyota&min_price=3000&max_price=9000` | Фильтрация |
| GET | `/api/cars/1/` | Детали автомобиля |
| POST | `/api/bookings/` | Создание заявки |

Пример JSON для POST `/api/bookings/`:

```json
{
  "customer_name": "Алина",
  "phone": "+996700000000",
  "car": 1,
  "start_date": "2027-01-10",
  "end_date": "2027-01-12"
}
```

Фотографии в демонстрационном каталоге загружаются по внешним URL. Для локальных изображений можно загрузить файл в поле «Фотография» через Django Admin; локальное изображение имеет приоритет над URL.

> Это учебная версия для локальной демонстрации. Перед публикацией в интернете необходимо заменить SECRET_KEY, отключить DEBUG, настроить production CORS/hosts и использовать защищённый сервер.
