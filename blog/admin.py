from django.contrib import admin
from .models import Author, Category, Article

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')  # แสดงชื่อและอีเมลในตาราง
    search_fields = ('name', 'email')  # ช่องค้นหาใน admin

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date')
    list_filter = ('published_date', 'author', 'categories')
    search_fields = ('title', 'content')
    filter_horizontal = ('categories',)  # ใช้ widget แนวนอนสำหรับ ManyToManyField
