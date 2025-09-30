from django.shortcuts import render, redirect
from .models import Post
from .form import PostForm
from django.urls import reverse
# Create your views here.
#CRUD

def post_list(request):
    posts= Post.objects.all()
    return render(request, 'posts/post_list.html', {'posts':posts})


def post_detail(request,id):
    single = Post.objects.get(id=id)
    return render(request, 'posts/posts_detail.html',{'post':single})

def new_post(request):
    if request.method == 'POST':
       form = PostForm(request.POST , request.FILES)
       if form.is_valid():
           myform=form.save(commit=False)
           myform.author=request.user
           myform.save()
           return redirect(reverse('blog:post_list'))
    else:
        print('in else')
        form = PostForm()
    return render(request, 'posts/new.html', {'form':form})

def edit_post(request,id):
    single = Post.objects.get(id=id)
    if request.method == 'POST':
       form = PostForm(request.POST , request.FILES, instance=single)
       if form.is_valid():
           form.save()
    else:
        print('in else')
        form = PostForm(instance=single)
    return render(request, 'posts/edit.html', {'form':form})


def delete_post(request,id):
    single = Post.objects.get(id=id)
    single.delete()
    return redirect(reverse('blog:post_list'))
    
    
  
  

