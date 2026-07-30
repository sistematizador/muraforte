from django.db import models
from apps.accounts.models import User
from apps.contents.models import Post
from django.utils.translation import gettext_lazy as _

class AnalyticsDaily(models.Model):
    """Substitui `analytics_daily`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    metric_name = models.CharField(max_length=64)
    metric_value = models.BigIntegerField(default=0)
    metric_source = models.CharField(max_length=50, null=True, blank=True)
    day_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'analytics_daily'
        verbose_name = _('Métrica Diária')
        verbose_name_plural = _('Métricas Diárias')


class AnalyticsRealtime(models.Model):
    """Substitui `analytics_realtime`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    metric_name = models.CharField(max_length=64)
    metric_value = models.BigIntegerField(default=0)
    metric_source = models.CharField(max_length=50, null=True, blank=True)
    recorded_at = models.DateTimeField()

    class Meta:
        db_table = 'analytics_realtime'
        verbose_name = _('Métrica em Tempo Real')
        verbose_name_plural = _('Métricas em Tempo Real')


class ContentView(models.Model):
    """Substitui `content_views`"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    viewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'content_views'
        verbose_name = _('Visualização de Conteúdo')
        verbose_name_plural = _('Visualizações de Conteúdos')
