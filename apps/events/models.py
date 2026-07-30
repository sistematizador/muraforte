from django.db import models
from apps.accounts.models import User
from apps.contents.models import Post
from django.utils.translation import gettext_lazy as _

class EventRegistration(models.Model):
    """Substitui `event_registrations`"""
    event = models.ForeignKey(Post, on_delete=models.CASCADE, limit_choices_to={'type': 'evento'}, related_name='registrations')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='event_registrations')
    status = models.CharField(max_length=20, default='inscrito')
    registered_at = models.DateTimeField(auto_now_add=True)
    checkin_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'event_registrations'
        verbose_name = _('Inscrição em Evento')
        verbose_name_plural = _('Inscrições em Eventos')
