from django.db import models
from django.utils.translation import gettext_lazy as _

class PlatformAd(models.Model):
    """Substitui `platform_ads`"""
    title = models.CharField(max_length=255)
    image_url = models.URLField(max_length=500)
    link_url = models.URLField(max_length=500)
    position = models.CharField(max_length=50, default='footer')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'platform_ads'
        verbose_name = _('Anúncio da Plataforma')
        verbose_name_plural = _('Anúncios da Plataforma')
