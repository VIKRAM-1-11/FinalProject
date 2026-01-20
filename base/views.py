from django.shortcuts import render,HttpResponse,redirect
from base.models import categories,Articles
from base.form import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required


# Create your views here.

def home(request):
    context={
        # "categories":categories.objects.all().order_by('-created_at'),
        "articles":Articles.objects.all().filter(status='published',is_trending=True).order_by('updated_at'),
        "articles_not_trending":Articles.objects.all().filter(status='published',is_trending=False).order_by('updated_at')
    }
    return render(request, "home.html",context)

def category_view(request,category_name):
    articles=Articles.objects.filter(category__category=category_name,is_trending=True)
    articles_not_trending=Articles.objects.filter(category__category=category_name,is_trending=False).order_by('updated_at')

    context={
        "articles":articles,
        "category_name":category_name,
        "articles_not_trending":articles_not_trending
    }
    return render(request,"category.html",context)

@login_required(login_url='login')
def article_view(request,slug):
    context={
        "article":Articles.objects.get(slug=slug)
    } 
    return render(request,"article.html",context)

def register(request):
    if request.method=="POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form=RegisterForm()

    context={
        "form":form
    }

    return render(request,"register.html",context)

def user_login(request):
    if request.method=="POST":
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect("home")
    else:
        form=AuthenticationForm()
    context={
        "form":form
    }
    return render(request,"login.html",context)

def user_logout(request):
    auth.logout(request)
    return redirect("home")
