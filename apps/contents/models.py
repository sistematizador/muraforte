from django.db import models
from apps.accounts.models import User
from django.utils.translation import gettext_lazy as _

class Post(models.Model):
    """Substitui `posts` com suporte a Artigos, Produtos, Serviços, Cursos e Vídeos (Panda Video)"""
    class PostType(models.TextChoices):
        ARTIGO = 'artigo', _('📝 Artigo / Post')
        PRODUTO = 'produto', _('🛍️ Produto (Vendas)')
        SERVICO = 'servico', _('💼 Serviço Profissional')
        CURSO = 'curso', _('🎓 Curso Online')
        VIDEO = 'video', _('▶️ Vídeo (Panda / YT)')

    class CourseLevel(models.TextChoices):
        INICIANTE = 'iniciante', _('Iniciante')
        INTERMEDIARIO = 'intermediario', _('Intermediário')
        AVANCADO = 'avancado', _('Avançado')
        TODOS = 'todos', _('Todos os Níveis')

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    type = models.CharField(max_length=20, choices=PostType.choices, default=PostType.ARTIGO)
    title = models.CharField(_('Título'), max_length=255, blank=True, null=True)
    caption = models.TextField(_('Resumo / Legenda'), blank=True, null=True)
    full_content = models.TextField(_('Conteúdo Completo'), blank=True, null=True)
    image_url = models.FileField(_('Imagem Principal / Capa'), upload_to='posts/', blank=True, null=True)
    
    # Vídeo & Panda Video
    video_url = models.URLField(_('URL do Vídeo (YT / Vimeo)'), max_length=500, blank=True, null=True)
    panda_video_id = models.CharField(_('Panda Video ID / Embed'), max_length=255, blank=True, null=True)

    # Conversão de Vendas & Links Externos
    price = models.DecimalField(_('Preço (R$)'), max_digits=10, decimal_places=2, null=True, blank=True)
    discount_price = models.DecimalField(_('Preço Promocional (R$)'), max_digits=10, decimal_places=2, null=True, blank=True)
    external_link = models.URLField(_('Link Externo / Checkout'), max_length=500, blank=True, null=True)
    button_text = models.CharField(_('Texto do Botão CTA'), max_length=100, default='Comprar Agora', blank=True, null=True)

    # Campos de Curso
    course_level = models.CharField(_('Nível do Curso'), max_length=20, choices=CourseLevel.choices, default=CourseLevel.TODOS, blank=True, null=True)
    
    is_public = models.BooleanField(_('Público'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'posts'
        ordering = ['-created_at']
        verbose_name = _('Publicação / Conteúdo')
        verbose_name_plural = _('Publicações / Conteúdos')

    def __str__(self):
        return f"[{self.get_type_display()}] {self.title or self.caption[:30] if self.caption else 'Sem título'}"


class PostImage(models.Model):
    """Múltiplas Imagens de Capa / Galeria para Posts, Produtos e Artigos"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='post_gallery/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'post_images'
        verbose_name = _('Imagem da Galeria')
        verbose_name_plural = _('Imagens da Galeria')


class CourseModule(models.Model):
    """Módulos de um Curso"""
    course = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='modules', limit_choices_to={'type': 'curso'})
    title = models.CharField(_('Título do Módulo'), max_length=255)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'course_modules'
        ordering = ['order']
        verbose_name = _('Módulo do Curso')
        verbose_name_plural = _('Módulos dos Cursos')

    def __str__(self):
        return f"Módulo: {self.title}"


class CourseLesson(models.Model):
    """Aulas de um Módulo do Curso"""
    module = models.ForeignKey(CourseModule, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(_('Título da Aula'), max_length=255)
    video_url = models.URLField(_('URL do Vídeo da Aula (Panda / YT)'), max_length=500, blank=True, null=True)
    panda_video_id = models.CharField(_('Panda Video ID'), max_length=255, blank=True, null=True)
    duration_minutes = models.PositiveIntegerField(_('Duração (minutos)'), default=10)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'course_lessons'
        ordering = ['order']
        verbose_name = _('Aula do Módulo')
        verbose_name_plural = _('Aulas dos Módulos')

    def __str__(self):
        return f"Aula: {self.title}"


class SavedItem(models.Model):
    """Substitui `saved_items`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_items')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='saved_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'saved_items'
        unique_together = ('user', 'post')
        verbose_name = _('Item Salvo')
        verbose_name_plural = _('Itens Salvos')


class CourseEnrollment(models.Model):
    """Substitui `course_enrollments`"""
    course = models.ForeignKey(Post, on_delete=models.CASCADE, limit_choices_to={'type': 'curso'})
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course_enrollments')
    progress_percent = models.PositiveSmallIntegerField(default=0)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'course_enrollments'
        verbose_name = _('Inscrição em Curso')
        verbose_name_plural = _('Inscrições em Cursos')


class CourseLessonClick(models.Model):
    """Substitui `course_lesson_clicks`"""
    course = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson_index = models.IntegerField()
    lesson_title = models.CharField(max_length=255, default='')
    clicked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'course_lesson_clicks'
        verbose_name = _('Clique em Aula')
        verbose_name_plural = _('Cliques em Aulas')
