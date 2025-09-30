from django.contrib import admin

# Register your models here.
from .models import Post

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'active', 'created_at', 'updated_at')
    search_fields = ('title', 'content')
    list_filter = ('active', 'created_at')


admin.site.register(Post, PostAdmin)
