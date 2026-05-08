from django.urls import path
from core import views

urlpatterns = [
    path('', views.index, name="register_page"),
    path('user/', views.postuser, name="post_user")
]