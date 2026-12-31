from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('trial/', views.book_trial, name='book-trial'),
    path('trial/booked/', views.booked, name='trial-booked'),
    path('admin/', admin.site.urls),
]
