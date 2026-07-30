from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.contrib.auth import login
from django.views import View
from django.http import JsonResponse
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .models import Profile, ProfileButton, ProfileSocial, ProfileWidget, ProfilePlugin
from apps.accounts.models import User
from apps.contents.models import Post, PostImage, CourseModule, CourseLesson, SavedItem
from apps.notifications.models import Notification


class ProfileDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, username):
        try:
            profile = Profile.objects.get(user__username=username)
            return JsonResponse({
                'username': profile.user.username,
                'name': profile.name,
                'bio': profile.bio,
                'status': profile.status,
            })
        except Profile.DoesNotExist:
            return JsonResponse({'error': 'Perfil não encontrado'}, status=404)


class DashboardView(LoginRequiredMixin, View):
    login_url = '/login/'

    def get(self, request):
        user = request.user
        active_tab = request.GET.get('tab', 'overview')
        
        profile, _ = Profile.objects.get_or_create(user=user, defaults={'name': user.username})
        socials, _ = ProfileSocial.objects.get_or_create(user=user)
        widgets, _ = ProfileWidget.objects.get_or_create(user=user)
        plugins, _ = ProfilePlugin.objects.get_or_create(user=user)
        buttons = ProfileButton.objects.filter(user=user).order_by('position')
        
        # Subperfis pertencentes ao usuário (ou se for subperfil, os subperfis do conta pai)
        main_account = user.parent_user if user.is_subprofile else user
        subprofiles = User.objects.filter(parent_user=main_account, is_subprofile=True).select_related('profile')
        my_posts = Post.objects.filter(user=user).prefetch_related('images', 'modules__lessons').order_by('-created_at')

        # Itens Salvos / Favoritos
        saved_items = SavedItem.objects.filter(user=user).select_related('post', 'post__user', 'post__user__profile')

        # Notificações
        user_notifications = Notification.objects.filter(user=user).select_related('sender', 'sender__profile')[:15]
        unread_notifications_count = Notification.objects.filter(user=user, is_read=False).count()

        # Estatísticas do Painel
        total_contents = my_posts.count()
        total_followers = user.followers.count()
        total_following = user.following.count()

        context = {
            'profile': profile,
            'socials': socials,
            'widgets': widgets,
            'plugins': plugins,
            'buttons': buttons,
            'subprofiles': subprofiles,
            'main_account': main_account,
            'my_posts': my_posts,
            'saved_items': saved_items,
            'user_notifications': user_notifications,
            'unread_notifications_count': unread_notifications_count,
            'active_tab': active_tab,
            'total_contents': total_contents,
            'total_followers': total_followers,
            'total_following': total_following,
            'post_type_choices': Post.PostType.choices,
        }
        return render(request, 'profiles/dashboard.html', context)

    def post(self, request):
        user = request.user
        profile = get_object_or_404(Profile, user=user)
        action = request.POST.get('action')
        redirect_tab = request.POST.get('active_tab', 'overview')

        if action == 'update_profile':
            profile.name = request.POST.get('name', profile.name)
            profile.bio = request.POST.get('bio', profile.bio)
            profile.status = request.POST.get('status', profile.status)
            if request.FILES.get('avatar'):
                profile.avatar = request.FILES['avatar']
            if request.FILES.get('cover'):
                profile.cover = request.FILES['cover']
            profile.save()
            
            socials, _ = ProfileSocial.objects.get_or_create(user=user)
            socials.instagram = request.POST.get('instagram', socials.instagram)
            socials.whatsapp = request.POST.get('whatsapp', socials.whatsapp)
            socials.youtube = request.POST.get('youtube', socials.youtube)
            socials.tiktok = request.POST.get('tiktok', socials.tiktok)
            socials.linkedin = request.POST.get('linkedin', socials.linkedin)
            socials.save()
            messages.success(request, "✅ Perfil atualizado com sucesso!")
            redirect_tab = 'profile'

        elif action == 'add_button':
            label = request.POST.get('label', '').strip()
            url = request.POST.get('url', '').strip()
            if label and url:
                count = ProfileButton.objects.filter(user=user).count()
                ProfileButton.objects.create(user=user, label=label, url=url, position=count + 1)
                messages.success(request, "🔗 Botão adicionado!")
            redirect_tab = 'buttons'

        elif action == 'delete_button':
            ProfileButton.objects.filter(user=user, id=request.POST.get('button_id')).delete()
            messages.success(request, "Botão removido.")
            redirect_tab = 'buttons'

        elif action == 'mark_notifications_read':
            Notification.objects.filter(user=user, is_read=False).update(is_read=True)
            messages.success(request, "Todas as notificações foram lidas.")
            redirect_tab = 'overview'

        elif action == 'create_post':
            # ─── Verificar limite do plano gratuito ───────────────────
            FREE_PLAN_LIMIT = 10
            if user.plan_status == 'free':
                current_count = Post.objects.filter(user=user).count()
                if current_count >= FREE_PLAN_LIMIT:
                    messages.error(request, f"❌ Você atingiu o limite de {FREE_PLAN_LIMIT} conteúdos do plano Gratuito. Faça upgrade para publicar mais!")
                    return redirect('/planos/')
            # ──────────────────────────────────────────────────────────

            post_type = request.POST.get('post_type', 'artigo')
            title = request.POST.get('title', '').strip()
            caption = request.POST.get('caption', '').strip()
            full_content = request.POST.get('full_content', '').strip()
            price = request.POST.get('price') or None
            discount_price = request.POST.get('discount_price') or None
            external_link = request.POST.get('external_link', '').strip() or None
            button_text = request.POST.get('button_text', '').strip() or 'Comprar Agora'
            course_level = request.POST.get('course_level', 'todos')
            video_url = request.POST.get('video_url', '').strip() or None
            panda_video_id = request.POST.get('panda_video_id', '').strip() or None
            main_image = request.FILES.get('image')

            post = Post(
                user=user,
                type=post_type,
                title=title or None,
                caption=caption or None,
                full_content=full_content or None,
                price=price,
                discount_price=discount_price,
                external_link=external_link,
                button_text=button_text,
                course_level=course_level,
                video_url=video_url,
                panda_video_id=panda_video_id,
                is_public=(request.POST.get('is_public') == 'on'),
            )
            if main_image:
                post.image_url = main_image
            post.save()

            gallery_files = request.FILES.getlist('gallery_images')
            for img_file in gallery_files:
                PostImage.objects.create(post=post, image=img_file)

            if post_type == 'curso':
                module_title = request.POST.get('module_title', '').strip()
                if module_title:
                    module = CourseModule.objects.create(course=post, title=module_title, order=1)
                    lesson_title = request.POST.get('lesson_title', '').strip()
                    lesson_video = request.POST.get('lesson_video', '').strip()
                    if lesson_title:
                        CourseLesson.objects.create(
                            module=module,
                            title=lesson_title,
                            video_url=lesson_video or None,
                            order=1
                        )

            messages.success(request, f"🚀 {post.get_type_display()} publicado com sucesso!")
            redirect_tab = 'contents'

        elif action == 'delete_post':
            Post.objects.filter(user=user, id=request.POST.get('post_id')).delete()
            messages.success(request, "Conteúdo excluído.")
            redirect_tab = 'contents'

        elif action == 'create_subprofile':
            from django.utils.crypto import get_random_string
            sub_username = request.POST.get('sub_username', '').strip().lower()
            sub_name = request.POST.get('sub_name', '').strip()
            
            # Se já for um subperfil, atribui à conta pai original
            parent_acc = user.parent_user if user.is_subprofile else user

            if not sub_username or not sub_name:
                messages.error(request, "Preencha o nome de usuário e nome do subperfil.")
            elif User.objects.filter(username__iexact=sub_username).exists():
                messages.error(request, f"O username @{sub_username} já está em uso.")
            else:
                sub_user = User.objects.create_user(
                    username=sub_username,
                    email=f"{sub_username}@sub.{parent_acc.username}",
                    password=get_random_string(12),
                    is_subprofile=True,
                    parent_user=parent_acc,
                )
                if hasattr(sub_user, 'profile'):
                    sub_user.profile.name = sub_name
                    sub_user.profile.save()
                messages.success(request, f"🏢 Subperfil @{sub_username} criado com sucesso!")
            redirect_tab = 'subprofiles'

        elif action == 'switch_subprofile':
            sub_id = request.POST.get('sub_user_id')
            main_acc = user.parent_user if user.is_subprofile else user
            sub_target = get_object_or_404(User, id=sub_id)

            # Verificar se o subperfil pertence à mesma conta pai
            if sub_target.parent_user == main_acc or sub_target == main_acc:
                login(request, sub_target)
                messages.success(request, f"🔄 Agora você está acessando como @{sub_target.username}!")
                return redirect('/dashboard/?tab=overview')
            else:
                messages.error(request, "Acesso não permitido a este subperfil.")

        elif action == 'switch_to_main':
            if user.is_subprofile and user.parent_user:
                parent_acc = user.parent_user
                login(request, parent_acc)
                messages.success(request, f"↩️ Você voltou para sua conta principal @{parent_acc.username}!")
                return redirect('/dashboard/?tab=overview')

        return redirect(f'/dashboard/?tab={redirect_tab}')


class PublicProfileView(View):
    def get(self, request, username):
        profile = get_object_or_404(Profile.objects.select_related('user'), user__username__iexact=username)
        user = profile.user
        tab = request.GET.get('tab', 'home')

        buttons = ProfileButton.objects.filter(user=user).order_by('position')
        socials = getattr(user, 'socials', None)
        widgets = getattr(user, 'widgets', None)
        plugins = getattr(user, 'plugins', None)

        followers_count = user.followers.count()
        following_count = user.following.count()
        posts_count = user.posts.filter(is_public=True).count()

        is_following = False
        is_my_profile = False
        if request.user.is_authenticated:
            is_my_profile = (request.user == user)
            if not is_my_profile:
                from apps.social.models import Follower
                is_following = Follower.objects.filter(
                    profile_user=user, follower_user=request.user
                ).exists()

        base_qs = user.posts.filter(is_public=True).prefetch_related('images', 'modules__lessons')
        tab_map = {
            'home': base_qs.order_by('-created_at'),
            'artigos': base_qs.filter(type='artigo').order_by('-created_at'),
            'produtos': base_qs.filter(type='produto').order_by('-created_at'),
            'servicos': base_qs.filter(type='servico').order_by('-created_at'),
            'cursos': base_qs.filter(type='curso').order_by('-created_at'),
            'videos': base_qs.filter(type='video').order_by('-created_at'),
        }
        posts = tab_map.get(tab, tab_map['home']).annotate(
            likes_count=Count('likes', distinct=True),
            comments_count=Count('comments', distinct=True)
        )[:30]

        tab_counts = {
            'home': base_qs.count(),
            'artigos': base_qs.filter(type='artigo').count(),
            'produtos': base_qs.filter(type='produto').count(),
            'servicos': base_qs.filter(type='servico').count(),
            'cursos': base_qs.filter(type='curso').count(),
            'videos': base_qs.filter(type='video').count(),
        }

        context = {
            'profile': profile,
            'user_obj': user,
            'tab': tab,
            'tab_counts': tab_counts,
            'buttons': buttons,
            'socials': socials,
            'widgets': widgets,
            'plugins': plugins,
            'posts': posts,
            'followers_count': followers_count,
            'following_count': following_count,
            'posts_count': posts_count,
            'is_following': is_following,
            'is_my_profile': is_my_profile,
            'post_types': Post.PostType.choices,
        }
        return render(request, 'profiles/public_profile.html', context)

    def post(self, request, username):
        if not request.user.is_authenticated:
            return redirect('login')
        profile_user = get_object_or_404(User, username__iexact=username)
        if profile_user == request.user:
            return redirect('public_profile', username=username)
        from apps.social.models import Follower
        obj, created = Follower.objects.get_or_create(
            profile_user=profile_user, follower_user=request.user
        )
        if not created:
            obj.delete()
        else:
            Notification.objects.create(
                user=profile_user,
                sender=request.user,
                type='follow',
                title='Novo seguidor',
                message=f"{request.user.username} começou a seguir você."
            )
        return redirect('public_profile', username=username)
