from django.urls import path
from .views import AuthStatusView, RegisterView, UserLoginView, UserLogoutView

urlpatterns = [
    path('status/', AuthStatusView.as_view(), name='auth_status'),
    path('cadastro/', RegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
]
