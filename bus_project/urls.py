from django.contrib import admin
from django.urls import path
from bus import views

urlpatterns = [

    # Admin
    path('admin/', admin.site.urls),

    # Home
    path('', views.home, name='home'),

    # Search Bus
    path('search/', views.search_bus, name='search_bus'),

    # Book Bus
    path('book/<int:bus_id>/', views.book_bus, name='book_bus'),

    # Confirm Seat Booking
    path('confirm/<int:bus_id>/', views.confirm_booking, name='confirm_booking'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

]