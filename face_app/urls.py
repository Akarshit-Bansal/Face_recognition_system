from django.urls import path
from . import views

urlpatterns = [
    path('', views.live_recognition, name='live_recognition'),
    path('register/', views.register_face, name='register_face'),
    path('recognize-api/', views.recognize_live_api, name='recognize_live_api'),
]
