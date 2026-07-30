from django.db.models.signals import post_save
from django.dispatch import receiver
from apps.accounts.models import User
from .models import Profile, ProfileSocial, ProfileWidget, ProfilePlugin, ProfileButton

@receiver(post_save, sender=User)
def create_user_profile_ecosystem(sender, instance, created, **kwargs):
    """
    Sinal executado automaticamente ao cadastrar um novo Usuário.
    Cria o ecossistema completo de perfil (Perfil, Redes Sociais, Widgets, Plugins e Botões padrão).
    """
    if created:
        # 1. Perfil Principal
        profile = Profile.objects.create(
            user=instance,
            name=instance.username.capitalize(),
            bio=f"Bem-vindo ao perfil oficial de @{instance.username} no MuraForte!"
        )

        # 2. Configurações de Redes Sociais
        ProfileSocial.objects.create(user=instance)

        # 3. Habilitação de Widgets
        ProfileWidget.objects.create(
            user=instance,
            widget_biocard=True,
            widget_contadores=True,
            widget_sociais=True,
            widget_postagens=True
        )

        # 4. Plugins
        ProfilePlugin.objects.create(user=instance)

        # 5. Botões iniciais de exemplo
        ProfileButton.objects.create(
            user=instance,
            label="🌐 Meu Site Oficial",
            url="https://muraforte.com",
            is_primary=True,
            position=1
        )
        ProfileButton.objects.create(
            user=instance,
            label="💬 Falar no WhatsApp",
            url="https://whatsapp.com",
            is_primary=False,
            position=2
        )
