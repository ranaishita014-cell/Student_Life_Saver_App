from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('assignment/', views.assignment, name='assignment_file'),
    path('notes/', views.notes, name='notes_file'),
]
