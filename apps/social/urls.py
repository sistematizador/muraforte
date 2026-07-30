from django.urls import path
from .views import ToggleLikeView, ToggleSaveView

urlpatterns = [
    path('like/<int:post_id>/', ToggleLikeView.as_view(), name='toggle_like'),
    path('save/<int:post_id>/', ToggleSaveView.as_view(), name='toggle_save'),
]
