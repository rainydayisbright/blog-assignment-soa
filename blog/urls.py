from django.urls import path
from . import views

# กำหนด namespace
app_name = 'blog'

urlpatterns = [
    path('articles/', views.article_list, name='article_list'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('authors/<int:pk>/', views.author_detail, name='author_detail'),
    path('categories/<int:pk>/', views.category_detail, name='category_detail'),
]