from django.urls import path
from . import views
from .views import GuestUpdateView, GuestDeleteView, GuestDetailView

app_name = 'guests'  # Тот самый префикс пространства имен

urlpatterns = [
    path('', views.GuestListView.as_view(), name='guest_list'),
    path('<int:pk>/', views.GuestDetailView.as_view(), name='guest_detail'),
    path('add/', views.GuestCreateView.as_view(), name='guest_add'),
    path('<int:pk>/edit/', GuestUpdateView.as_view(), name='guest_edit'),
    path('<int:pk>/delete/', GuestDeleteView.as_view(), name='guest_delete'),
    path('<int:pk>/', GuestDetailView.as_view(), name='guest_detail'),
]
