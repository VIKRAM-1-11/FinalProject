from django.urls import path
from base import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("", views.home, name="home"),
    path("category/<str:category_name>/",views.category_view,name="category_view"),
    path("article/<str:slug>/",views.article_view,name="article_view"),
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name="login"),
    path('logout/',views.user_logout,name="logout"),

]