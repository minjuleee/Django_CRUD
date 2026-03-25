from django.urls import path
from . import views

urlpatterns = [
  # path('경로/', 실행할 함수의 위치)
  path('', views.acounts, name='acounts'),
]