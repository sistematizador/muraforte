from django.urls import path
from .views import ProfileDetailView

urlpatterns = [
    # Apenas a API endpoint de perfil — rotas web (dashboard, public_profile) vivem em config/urls.py
    path('api/<str:username>/', ProfileDetailView.as_view(), name='profile_api'),
]
