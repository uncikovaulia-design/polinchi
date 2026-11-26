from django.contrib import admin
from .models import Post, Tag, Comment
from django.contrib import admin
from .models import Post, Tag, Comment, ContactMessage # <-- Добавили ContactMessage

# Регистрируем Посты
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    # Это сделает выбор тегов очень удобным (два окошка со стрелочками)
    filter_horizontal = ('tags',) 

# Регистрируем Теги
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)

# Регистрируем Комментарии
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'created_at')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    readonly_fields = ('name', 'email', 'message', 'created_at') # Чтобы нельзя было случайно изменить текст сообщения