from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Adv
from django.db.models import Q

def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')
    # Рандомная реклама
    advs = Adv.objects.order_by('?')[:4]
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs
    }
    return render(request, "index.html", context)

def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    context = {
        'posts': posts
    }
    return render(request, "all-news.html", context)


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    context = {
        'category': category,
        'posts': posts
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    return render(request, "search.html")

def search_results(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    context = {
        'results': results,
        'query': query
    }
    return render(request, "search-results.html", context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # 4 случайных поста, кроме текущего
    similar_posts = Post.objects.exclude(pk=pk).order_by('?')[:4]
    # Рандомная реклама
    advs = Adv.objects.order_by('?')[:2]
    
    context = {
        'post': post,
        'similar_posts': similar_posts,
        'advs': advs
    }
    return render(request, "read-news.html", context)