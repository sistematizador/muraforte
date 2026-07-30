from django.contrib import admin
from .models import Follower, PostLike, Comment, CommentLike

@admin.register(Follower)
class FollowerAdmin(admin.ModelAdmin):
    list_display = ('profile_user', 'follower_user', 'is_member', 'created_at')

@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'created_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'user', 'has_creator_heart', 'created_at')
    search_fields = ('content', 'user__username')

@admin.register(CommentLike)
class CommentLikeAdmin(admin.ModelAdmin):
    list_display = ('comment', 'user', 'created_at')
