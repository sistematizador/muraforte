from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import PostLike, Follower, Comment
from apps.contents.models import Post, SavedItem
from apps.notifications.models import Notification

class ToggleLikeView(LoginRequiredMixin, View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        like, created = PostLike.objects.get_or_create(user=request.user, post=post)
        
        if not created:
            like.delete()
            is_liked = False
        else:
            is_liked = True
            # Criar notificação para o autor do post
            if post.user != request.user:
                Notification.objects.create(
                    user=post.user,
                    sender=request.user,
                    type='like',
                    title='Nova curtida',
                    message=f"{request.user.username} curtiu seu conteúdo '{post.title or 'publicação'}'."
                )

        likes_count = post.likes.count()

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'is_liked': is_liked, 'likes_count': likes_count})

        return redirect(request.META.get('HTTP_REFERER', 'home'))


class ToggleSaveView(LoginRequiredMixin, View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        saved_item, created = SavedItem.objects.get_or_create(user=request.user, post=post)

        if not created:
            saved_item.delete()
            is_saved = False
        else:
            is_saved = True

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'is_saved': is_saved})

        return redirect(request.META.get('HTTP_REFERER', 'home'))
