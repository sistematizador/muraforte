from .models import Notification

def notifications_processor(request):
    """Disponibiliza o número de notificações não lidas globalmente nos templates"""
    if request.user.is_authenticated:
        unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
        recent_notifications = Notification.objects.filter(user=request.user).select_related('sender')[:5]
        return {
            'global_unread_notifications_count': unread_count,
            'global_recent_notifications': recent_notifications,
        }
    return {
        'global_unread_notifications_count': 0,
        'global_recent_notifications': [],
    }
