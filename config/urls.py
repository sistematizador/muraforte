from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.accounts.views import RegisterView, UserLoginView, UserLogoutView
from apps.contents.views import HomeFeedView, ContentDetailView, CourseManagerView, PlansView
from apps.profiles.views import DashboardView, PublicProfileView

urlpatterns = [
    # ─── Páginas Principais
    path('', HomeFeedView.as_view(), name='home'),
    path('planos/', PlansView.as_view(), name='plans'),
    path('cadastro/', RegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),

    # ─── Painel do Criador
    path('dashboard/', DashboardView.as_view(), name='dashboard'),

    # ─── Conteúdos
    path('conteudo/<int:pk>/', ContentDetailView.as_view(), name='content_detail'),
    path('conteudo/<int:pk>/curso/', CourseManagerView.as_view(), name='course_manager'),

    # ─── Perfis Públicos
    path('p/<str:username>/', PublicProfileView.as_view(), name='public_profile'),

    # ─── Admin & APIs (prefixados, não interferem com named URLs)
    path('admin/', admin.site.urls),
    path('api/v1/accounts/', include('apps.accounts.urls')),
    path('api/v1/profiles/', include('apps.profiles.urls')),
    path('api/v1/contents/', include('apps.contents.urls')),
    path('api/v1/social/', include('apps.social.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
