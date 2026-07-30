from django.contrib import admin
from .models import Post, PostImage, CourseModule, CourseLesson, SavedItem, CourseEnrollment, CourseLessonClick

class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1

class CourseLessonInline(admin.TabularInline):
    model = CourseLesson
    extra = 1

@admin.register(CourseModule)
class CourseModuleAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order')
    inlines = [CourseLessonInline]

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'type', 'title', 'price', 'is_public', 'created_at')
    list_filter = ('type', 'is_public')
    search_fields = ('title', 'caption', 'full_content', 'user__username')
    inlines = [PostImageInline]

@admin.register(SavedItem)
class SavedItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')

@admin.register(CourseEnrollment)
class CourseEnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'progress_percent', 'enrolled_at')

@admin.register(CourseLessonClick)
class CourseLessonClickAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'lesson_title', 'clicked_at')
