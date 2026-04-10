from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ad, Category, City, Favorite
from .forms import UserRegisterForm, AdForm

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('ad_list')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('ad_list')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('ad_list')

def ad_list_view(request, category_slug=None):
    ads = Ad.objects.all().order_by('-is_top', '-created_at')
    categories = Category.objects.all()
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        ads = ads.filter(category=category)
    return render(request, 'core_app/ad_list.html', {'ads': ads, 'categories': categories})

@login_required
def ad_create_view(request):
    if request.method == 'POST':
        form = AdForm(request.POST, request.FILES)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.author = request.user
            ad.save()
            return redirect('ad_detail', id=ad.uid)
    else:
        form = AdForm()
    return render(request, 'core_app/ad_form.html', {'form': form})

def ad_detail_view(request, id):
    ad = get_object_or_404(Ad, uid=id)
    return render(request, 'core_app/ad_detail.html', {'ad': ad})

@login_required
def ad_update_view(request, id):
    ad = get_object_or_404(Ad, uid=id, author=request.user)
    if request.method == 'POST':
        form = AdForm(request.POST, request.FILES, instance=ad)
        if form.is_valid():
            form.save()
            return redirect('ad_detail', id=ad.uid)
    else:
        form = AdForm(instance=ad)
    return render(request, 'core_app/ad_form.html', {'form': form})

@login_required
def ad_delete_view(request, id):
    ad = get_object_or_404(Ad, uid=id, author=request.user)
    if request.method == 'POST':
        ad.delete()
        return redirect('ad_list')
    return render(request, 'core_app/ad_confirm_delete.html', {'ad': ad})

@login_required
def toggle_favorite(request, id):
    ad = get_object_or_404(Ad, uid=id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, ad=ad)
    if not created:
        favorite.delete()
    return redirect('ad_detail', id=ad.uid)

@login_required
def profile_view(request):
    user_ads = Ad.objects.filter(author=request.user)
    favorites = Favorite.objects.filter(user=request.user).select_related('ad')
    return render(request, 'core_app/profile.html', {'user_ads': user_ads, 'favorites': favorites})