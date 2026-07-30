from django.db import models
from apps.accounts.models import User
from apps.contents.models import Post
from django.utils.translation import gettext_lazy as _

class Follower(models.Model):
    """Substitui `followers`"""
    profile_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    follower_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    is_member = models.BooleanField(default=False)
    member_since = models.DateTimeField(null=True, blank=True)
    member_expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'followers'
        unique_together = ('profile_user', 'follower_user')
        verbose_name = _('Seguidor / Membro')
        verbose_name_plural = _('Seguidores / Membros')


class PostLike(models.Model):
    """Substitui `post_likes`"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='post_likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'post_likes'
        unique_together = ('post', 'user')
        verbose_name = _('Curtida de Post')
        verbose_name_plural = _('Curtidas de Posts')


class Comment(models.Model):
    """Substitui `comments` com suporte a comentários encadeados (replies)"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    content = models.TextField(_('Conteúdo'))
    has_creator_heart = models.BooleanField(_('Coração do Criador'), default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comments'
        ordering = ['created_at']
        verbose_name = _('Comentário')
        verbose_name_plural = _('Comentários')

    def __str__(self):
        return f"Comentário por @{self.user.username} no post #{self.post_id}"


class CommentLike(models.Model):
    """Substitui `comment_likes`"""
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comment_likes'
        unique_together = ('comment', 'user')
        verbose_name = _('Curtida em Comentário')
        verbose_name_plural = _('Curtidas em Comentários')
