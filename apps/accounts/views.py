from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.views import View
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .forms import UserRegistrationForm

class AuthStatusView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        if request.user.is_authenticated:
            return JsonResponse({
                'authenticated': True,
                'user': {
                    'id': request.user.id,
                    'username': request.user.username,
                    'email': request.user.email,
                    'plan_status': request.user.plan_status,
                }
            })
        return JsonResponse({'authenticated': False})


class RegisterView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = UserRegistrationForm()
        return render(request, 'accounts/register.html', {'form': form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()  # Triggers signal post_save -> auto-creates profile!
            login(request, user)
            messages.success(request, f"Seja bem-vindo, {user.username}! Seu perfil foi criado com sucesso.")
            return redirect('dashboard')
        return render(request, 'accounts/register.html', {'form': form})


class UserLoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'accounts/login.html')

    def post(self, request):
        email_or_username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=email_or_username, password=password)
        if not user and '@' in email_or_username:
            try:
                from .models import User
                u = User.objects.get(email__iexact=email_or_username)
                user = authenticate(request, username=u.username, password=password)
            except User.DoesNotExist:
                user = None

        if user is not None:
            if user.is_banned:
                messages.error(request, "Sua conta está suspensa. Entre em contato com o suporte.")
                return render(request, 'accounts/login.html')
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Credenciais inválidas. Verifique seu e-mail/usuário e senha.")
            return render(request, 'accounts/login.html')


class UserLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')
