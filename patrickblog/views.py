# from django.shortcuts import render
# from .models import Post

# def home(request):
#     posts = Post.objects.all().order_by('-created_at') 
#     return render(request, 'patrickblog/home.html', {'posts': posts})

from django.shortcuts import render, get_object_or_404
from .models import Post

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'patrickblog/home.html', {'posts': posts})

def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'patrickblog/detail.html', {'post': post})