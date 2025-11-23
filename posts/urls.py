from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.create_post, name='create_post'),
    path('profile/<str:username>/', views.profile, name='profile'),
]
