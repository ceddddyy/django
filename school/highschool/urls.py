from django.urls import path
from . import views

urlpatterns = [
    path('highschool/', views.post_create, name='post_create'),
    path('', views.home, name='home'),
]