from django.urls import path
from .views import (
    StudentCreateView,
    StudentListView,
    StudentUpdateView,
    StudentDeleteView
)

urlpatterns = [
    path('create/', StudentCreateView.as_view(), name='create'),
    path('read/', StudentListView.as_view(), name='read'),
    path('update/<int:pk>/', StudentUpdateView.as_view(), name='update'),
    path('delete/<int:pk>/', StudentDeleteView.as_view(), name='delete'),
]
