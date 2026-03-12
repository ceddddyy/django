from django.shortcuts import render, redirect
from .forms import PostForm


def home(request):
    return render (request, 'highschool/home.html')


def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('post_create')
    else:
        form = PostForm()
    return render(request, 'highschool/post_form.html', {'form': form})
