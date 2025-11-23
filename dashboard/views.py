from django.shortcuts import render
from django.contrib.auth.models import User
from posts.models import Post

def index(request):
    users = User.objects.all()
    posts = Post.objects.all()
    return render(request, 'dashboard/index.html', {'users': users, 'posts': posts})
