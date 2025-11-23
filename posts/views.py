from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Post

def create_post(request):
    if request.method == 'POST':
        text = request.POST['text']
        image = request.FILES.get('image')
        Post.objects.create(user=request.user, text=text, image=image)
        return redirect(f'/profile/{request.user.username}')

    return render(request, 'posts/create_post.html')

def profile(request, username):
    user = User.objects.get(username=username)
    posts = Post.objects.filter(user=user).order_by('-created_at')
    return render(request, 'posts/profile.html', {'profile_user': user, 'posts': posts})
