from django.urls import path
from .views import CarListView, CarDetailView, BookingCreateView, BrandListView
urlpatterns = [path('cars/', CarListView.as_view()), path('cars/brands/', BrandListView.as_view()), path('cars/<int:pk>/', CarDetailView.as_view()), path('bookings/', BookingCreateView.as_view())]
