from django.shortcuts import render, get_object_or_404
from .models import Article, Author, Category

def article_list(request):
    # แสดงรายละเอียดบทความทั้งหมด
    articles = Article.objects.all().order_by('-published_date')
    return render(request, 'blog/article_list.html', {'articles': articles})

def article_detail(request, pk):
    # แสดงรายละเอียดบทความเดียว
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'blog/article_detail.html', {'article': article})

def author_detail(request, pk):
    # แสดงรายละเอียดผู้เขียนและบทความทั้งหมดของคนนี้
    author = get_object_or_404(Author, pk=pk)
    articles = Article.objects.filter(author=author)
    return render(request, 'blog/author_detail.html',
                  {'author': author, 'articles': articles})

def category_detail(request, pk):
    # แสดงรายละเอียดหมดหมู่และบทความทั้งหมดในหมวดหมู่นี้
    category = get_object_or_404(Category, pk=pk)
    articles = category.article_set.all()
    return render(request, 'blog/category_detail.html',
                  {'category': category, 'articles': articles})