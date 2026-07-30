from django.db import models
from apps.accounts.models import User
from django.utils.translation import gettext_lazy as _

class Profile(models.Model):
    """Substitui `profiles`"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='profile')
    name = models.CharField(_('Nome de Exibição'), max_length=100, default='Sistematizador')
    bio = models.TextField(_('Biografia'), blank=True, null=True)
    avatar = models.ImageField(_('Avatar'), upload_to='avatars/', default='avatars/avatar.png')
    cover = models.ImageField(_('Banner de Capa'), upload_to='covers/', default='covers/default_cover.jpg', blank=True, null=True)
    status = models.CharField(_('Status'), max_length=20, default='online')
    show_counters = models.BooleanField(_('Exibir Contadores'), default=False)
    theme_config = models.JSONField(_('Configuração de Tema'), default=dict, blank=True)

    class Meta:
        db_table = 'profiles'
        verbose_name = _('Perfil')
        verbose_name_plural = _('Perfis')

    def __str__(self):
        return f"Perfil: {self.name} (@{self.user.username})"


class ProfileButton(models.Model):
    """Substitui `profile_buttons`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='buttons')
    label = models.CharField(_('Rótulo'), max_length=100)
    url = models.URLField(_('URL'), max_length=500)
    is_primary = models.BooleanField(_('Destaque Principal'), default=False)
    position = models.IntegerField(_('Posição'), default=0)

    class Meta:
        db_table = 'profile_buttons'
        ordering = ['position']
        verbose_name = _('Botão do Perfil')
        verbose_name_plural = _('Botões do Perfil')


class ProfileSocial(models.Model):
    """Substitui `profile_socials`"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='socials')
    instagram = models.CharField(max_length=255, blank=True, default='')
    youtube = models.CharField(max_length=255, blank=True, default='')
    whatsapp = models.CharField(max_length=255, blank=True, default='')
    tiktok = models.CharField(max_length=255, blank=True, default='')
    linkedin = models.CharField(max_length=255, blank=True, default='')

    class Meta:
        db_table = 'profile_socials'
        verbose_name = _('Redes Sociais do Perfil')
        verbose_name_plural = _('Redes Sociais dos Perfis')


class ProfileWidget(models.Model):
    """Substitui `profile_widgets`"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='widgets')
    widget_biocard = models.BooleanField(default=True)
    widget_contadores = models.BooleanField(default=True)
    widget_sociais = models.BooleanField(default=True)
    widget_postagens = models.BooleanField(default=False)
    widget_eventos = models.BooleanField(default=False)

    class Meta:
        db_table = 'profile_widgets'
        verbose_name = _('Widgets do Perfil')
        verbose_name_plural = _('Widgets dos Perfis')


class ProfilePlugin(models.Model):
    """Substitui `profile_plugins`"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='plugins')
    plugin_loja = models.BooleanField(default=True)
    plugin_agenda = models.BooleanField(default=True)
    plugin_cursos = models.BooleanField(default=True)
    plugin_chat = models.BooleanField(default=False)
    plugin_newsletter = models.BooleanField(default=False)

    class Meta:
        db_table = 'profile_plugins'
        verbose_name = _('Plugins do Perfil')
        verbose_name_plural = _('Plugins dos Perfis')


class ProfileHorario(models.Model):
    """Substitui `profile_horarios`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='horarios')
    dia = models.CharField(max_length=3)  # seg, ter, qua...
    is_active = models.BooleanField(default=True)
    abrir = models.TimeField(default='09:00:00')
    fechar = models.TimeField(default='18:00:00')

    class Meta:
        db_table = 'profile_horarios'
        verbose_name = _('Horário de Funcionamento')
        verbose_name_plural = _('Horários de Funcionamento')


class ProfileGroup(models.Model):
    """Substitui `profile_groups`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='profile_groups')
    tab_id = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    post_ids = models.TextField(help_text="Lista de IDs de posts em JSON")
    seo_title = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'profile_groups'
        verbose_name = _('Grupo / Aba do Perfil')
        verbose_name_plural = _('Grupos / Abas dos Perfis')


class ProfilePinnedContent(models.Model):
    """Substitui `profile_pinned_contents`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pinned_contents')
    tab_id = models.CharField(max_length=50)
    post_id = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'profile_pinned_contents'
        verbose_name = _('Conteúdo Fixado')
        verbose_name_plural = _('Conteúdos Fixados')


class ProfileSwitchLog(models.Model):
    """Substitui `profile_switches`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='switches_performed')
    target_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='switches_received')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, null=True, blank=True)
    switched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'profile_switches'
        verbose_name = _('Log de Alternância de Perfil')
        verbose_name_plural = _('Logs de Alternância de Perfis')
