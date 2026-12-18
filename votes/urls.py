from django.urls import path
from . import views

urlpatterns = [
    path('votes/', views.hello, name='hello'),
]