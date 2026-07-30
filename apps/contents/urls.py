from django.urls import path
from .views import ContentDetailView

urlpatterns = [
    # Apenas endpoints de API — rotas web (home, conteudo/pk) vivem em config/urls.py
    path('api-feed/', ContentDetailView.as_view(), name='api_feed_placeholder'),
]
