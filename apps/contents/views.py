from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Count, Q, FloatField, ExpressionWrapper, F
from django.db.models.functions import Coalesce
from django.utils import timezone
from datetime import timedelta
from .models import Post, PostImage, CourseModule, CourseLesson, SavedItem
from apps.accounts.models import User
from apps.profiles.models import Profile
from apps.social.models import Comment, PostLike, Follower


FEED_PAGE_SIZE = 15  # posts per page for infinite scroll


class HomeFeedView(View):
    def get(self, request):
        content_type = request.GET.get('type', 'todos')
        feed_mode = request.GET.get('mode', 'trending')  # trending | following | recent
        query = request.GET.get('q', '').strip()
        page = int(request.GET.get('page', 1))
        is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest'

        now = timezone.now()
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        week_ago = now - timedelta(days=7)

        posts_qs = Post.objects.filter(is_public=True).select_related(
            'user', 'user__profile'
        ).prefetch_related('images').annotate(
            likes_count=Count('likes', distinct=True),
            comments_count=Count('comments', distinct=True),
        )

        # Filtro de busca
        if query:
            posts_qs = posts_qs.filter(
                Q(title__icontains=query) |
                Q(caption__icontains=query) |
                Q(user__username__icontains=query) |
                Q(user__profile__name__icontains=query)
            )

        # Filtro de tipo de conteúdo
        if content_type != 'todos':
            posts_qs = posts_qs.filter(type=content_type)

        # ─── FEED DE QUEM SIGO ───────────────────────────────────
        if feed_mode == 'following' and request.user.is_authenticated:
            followed_ids = Follower.objects.filter(
                follower_user=request.user
            ).values_list('profile_user_id', flat=True)
            posts_qs = posts_qs.filter(user_id__in=followed_ids)

        # ─── ALGORITMO DE TENDÊNCIAS DIÁRIAS ────────────────────
        elif feed_mode == 'trending':
            # Score = (likes * 3) + (comments * 2) + recência
            # Posts de hoje têm prioridade, depois últimos 7 dias
            posts_qs = posts_qs.filter(created_at__gte=week_ago).annotate(
                engagement_score=ExpressionWrapper(
                    (Coalesce(Count('likes', distinct=True), 0) * 3) +
                    (Coalesce(Count('comments', distinct=True), 0) * 2),
                    output_field=FloatField()
                )
            ).order_by('-engagement_score', '-created_at')

        # ─── FEED RECENTE ─────────────────────────────────────────
        else:
            posts_qs = posts_qs.order_by('-created_at')

        # Paginação para infinite scroll
        offset = (page - 1) * FEED_PAGE_SIZE
        posts = list(posts_qs[offset: offset + FEED_PAGE_SIZE])
        has_more = posts_qs.count() > offset + FEED_PAGE_SIZE

        # ─── Contagens para filtros de tipo
        base_public = Post.objects.filter(is_public=True)
        counts = {
            'todos': base_public.count(),
            'artigo': base_public.filter(type='artigo').count(),
            'produto': base_public.filter(type='produto').count(),
            'servico': base_public.filter(type='servico').count(),
            'curso': base_public.filter(type='curso').count(),
            'video': base_public.filter(type='video').count(),
        }

        # ─── Top Criadores (sidebar)
        top_creators = Profile.objects.select_related('user').annotate(
            followers_count=Count('user__followers', distinct=True),
            posts_count=Count('user__posts', distinct=True)
        ).filter(user__is_subprofile=False).order_by('-followers_count', '-posts_count')[:6]

        # ─── Quem publicou hoje (usuários que o logado segue)
        published_today = []
        if request.user.is_authenticated:
            followed_ids = Follower.objects.filter(
                follower_user=request.user
            ).values_list('profile_user_id', flat=True)
            published_today = Profile.objects.filter(
                user_id__in=followed_ids,
                user__posts__created_at__gte=today_start,
                user__posts__is_public=True
            ).select_related('user').distinct()[:5]

        if is_ajax:
            from django.template.loader import render_to_string
            html = render_to_string('partials/feed_posts.html', {
                'posts': posts,
                'request': request
            })
            return JsonResponse({'html': html, 'has_more': has_more, 'page': page})

        context = {
            'posts': posts,
            'counts': counts,
            'current_type': content_type,
            'feed_mode': feed_mode,
            'search_query': query,
            'top_creators': top_creators,
            'published_today': published_today,
            'has_more': has_more,
            'current_page': page,
        }
        return render(request, 'pages/index.html', context)


class ContentDetailView(View):
    def get(self, request, pk):
        post = get_object_or_404(
            Post.objects.select_related('user', 'user__profile').prefetch_related(
                'images', 'modules__lessons'
            ).annotate(
                likes_count=Count('likes', distinct=True),
                comments_count=Count('comments', distinct=True)
            ),
            pk=pk
        )

        comments = Comment.objects.filter(post=post, parent__isnull=True).select_related(
            'user', 'user__profile'
        ).prefetch_related('replies__user__profile').order_by('-created_at')

        is_liked = False
        is_saved = False
        if request.user.is_authenticated:
            is_liked = PostLike.objects.filter(post=post, user=request.user).exists()
            is_saved = SavedItem.objects.filter(post=post, user=request.user).exists()

        related_posts = Post.objects.filter(
            user=post.user, is_public=True
        ).exclude(pk=post.pk).prefetch_related('images').annotate(
            likes_count=Count('likes', distinct=True)
        ).order_by('-likes_count', '-created_at')[:4]

        # Estatísticas do criador para sidebar
        creator_profile = post.user.profile
        creator_followers = post.user.followers.count()
        creator_posts_count = Post.objects.filter(user=post.user, is_public=True).count()
        from apps.social.models import Follower as FollowerModel
        is_following_creator = False
        if request.user.is_authenticated and request.user != post.user:
            is_following_creator = FollowerModel.objects.filter(
                profile_user=post.user, follower_user=request.user
            ).exists()

        context = {
            'post': post,
            'comments': comments,
            'is_liked': is_liked,
            'is_saved': is_saved,
            'related_posts': related_posts,
            'creator_profile': creator_profile,
            'creator_followers': creator_followers,
            'creator_posts_count': creator_posts_count,
            'is_following_creator': is_following_creator,
        }
        return render(request, 'contents/content_detail.html', context)

    def post(self, request, pk):
        if not request.user.is_authenticated:
            return redirect('login')

        post = get_object_or_404(Post, pk=pk)
        content_text = request.POST.get('content', '').strip()
        parent_id = request.POST.get('parent_id')

        if content_text:
            parent_comment = None
            if parent_id:
                parent_comment = Comment.objects.filter(id=parent_id, post=post).first()
            Comment.objects.create(
                post=post,
                user=request.user,
                content=content_text,
                parent=parent_comment
            )
        return redirect('content_detail', pk=pk)


class CourseManagerView(LoginRequiredMixin, View):
    login_url = '/login/'

    def get(self, request, pk):
        course = get_object_or_404(Post, pk=pk, user=request.user, type='curso')
        modules = course.modules.prefetch_related('lessons').all()
        context = {'course': course, 'modules': modules}
        return render(request, 'contents/course_manager.html', context)

    def post(self, request, pk):
        course = get_object_or_404(Post, pk=pk, user=request.user, type='curso')
        action = request.POST.get('action')

        if action == 'add_module':
            title = request.POST.get('module_title', '').strip()
            if title:
                order = course.modules.count() + 1
                CourseModule.objects.create(course=course, title=title, order=order)
                messages.success(request, f"✅ Módulo '{title}' adicionado!")
        elif action == 'add_lesson':
            module_id = request.POST.get('module_id')
            module = get_object_or_404(CourseModule, id=module_id, course=course)
            lesson_title = request.POST.get('lesson_title', '').strip()
            panda_id = request.POST.get('panda_video_id', '').strip()
            video_url = request.POST.get('video_url', '').strip()
            duration = request.POST.get('duration_minutes', 10)
            if lesson_title:
                order = module.lessons.count() + 1
                CourseLesson.objects.create(
                    module=module, title=lesson_title,
                    panda_video_id=panda_id or None,
                    video_url=video_url or None,
                    duration_minutes=int(duration), order=order,
                )
                messages.success(request, f"✅ Aula '{lesson_title}' adicionada!")
        elif action == 'delete_module':
            CourseModule.objects.filter(id=request.POST.get('module_id'), course=course).delete()
        elif action == 'delete_lesson':
            CourseLesson.objects.filter(id=request.POST.get('lesson_id'), module__course=course).delete()

        return redirect('course_manager', pk=pk)


class PlansView(View):
    FAQ = [
        {'q': 'Posso mudar de plano depois?', 'a': 'Sim! Você pode fazer upgrade ou downgrade a qualquer momento pelo painel do criador.'},
        {'q': 'Aceitam quais formas de pagamento?', 'a': 'Cartão de crédito, PIX e boleto bancário através de nossa plataforma de pagamentos parceira.'},
    ]

    def get(self, request):
        return render(request, 'pages/plans.html', {'faq': self.FAQ})

