from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """
    Modelo de Usuário Personalizado MuraForte.
    Substitui a tabela `users`.
    """
    class PlanStatus(models.TextChoices):
        FREE = 'free', _('Gratuito')
        PRO = 'pro', _('Pro')
        VIP = 'vip', _('VIP')

    email = models.EmailField(_('E-mail'), unique=True)
    is_subprofile = models.BooleanField(_('É Subperfil'), default=False)
    parent_user = models.ForeignKey(
        'self', on_delete=models.CASCADE, null=True, blank=True,
        related_name='subprofiles', verbose_name=_('Usuário Pai')
    )
    is_admin = models.BooleanField(_('Administrador do Sistema'), default=False)
    is_banned = models.BooleanField(_('Banido'), default=False)
    plan_status = models.CharField(
        _('Status do Plano'), max_length=20, choices=PlanStatus.choices, default=PlanStatus.FREE
    )
    plan_expires_at = models.DateTimeField(_('Expiração do Plano'), null=True, blank=True)

    # Verificação de E-mail e Recuperação de Senha
    email_verified = models.BooleanField(_('E-mail Verificado'), default=False)
    email_verification_code = models.CharField(max_length=20, null=True, blank=True)
    email_verification_expires_at = models.DateTimeField(null=True, blank=True)
    forgot_password_code = models.CharField(max_length=20, null=True, blank=True)
    forgot_password_expires_at = models.DateTimeField(null=True, blank=True)

    last_login_at = models.DateTimeField(_('Último Login'), null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        db_table = 'users'
        verbose_name = _('Usuário')
        verbose_name_plural = _('Usuários')

    def __str__(self):
        return f"{self.username} ({self.email})"


class SubprofileAdminAccess(models.Model):
    """Substitui `subprofile_admin_access`"""
    admin_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='administered_subprofiles')
    subprofile_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admins')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'subprofile_admin_access'
        verbose_name = _('Acesso Admin a Subperfil')
        verbose_name_plural = _('Acessos Admin a Subperfis')


class SubprofileModeratorAccess(models.Model):
    """Substitui `subprofile_moderator_access`"""
    moderator_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='moderated_subprofiles')
    subprofile_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='moderators')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'subprofile_moderator_access'
        verbose_name = _('Acesso Moderador a Subperfil')
        verbose_name_plural = _('Acessos Moderador a Subperfis')


class SubprofileTransferRequest(models.Model):
    """Substitui `subprofile_transfer_requests`"""
    class Status(models.TextChoices):
        PENDING = 'pending', _('Pendente')
        ACCEPTED = 'accepted', _('Aceito')
        REJECTED = 'rejected', _('Rejeitado')
        CANCELLED = 'cancelled', _('Cancelado')

    subprofile_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transfer_requests')
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transfers_sent')
    target_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transfers_received')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'subprofile_transfer_requests'
        verbose_name = _('Solicitação de Transferência')
        verbose_name_plural = _('Solicitações de Transferência')
