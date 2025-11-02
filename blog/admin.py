from django.contrib import admin

# Register your models here.
from .models import Post, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title","category","is_published","updated_at")
    #prepopulated_fields = {"slug": ("title",)}
    pass
