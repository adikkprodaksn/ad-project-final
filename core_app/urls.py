from django.urls import path
from . import views

urlpatterns = [
    path('', views.ad_list_view, name='ad_list'),
    path('category/<slug:category_slug>/', views.ad_list_view, name='category_list'),
    path('ad/new/', views.ad_create_view, name='ad_create'),
    path('ad/<uuid:id>/', views.ad_detail_view, name='ad_detail'),
    path('ad/<uuid:id>/edit/', views.ad_update_view, name='ad_update'),
    path('ad/<uuid:id>/delete/', views.ad_delete_view, name='ad_delete'),
    path('ad/<uuid:id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('profile/', views.profile_view, name='profile'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]