# from django.contrib import admin

# # Register your models here.
# from .models import Post

# admin.site.register(Post)

from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'content')