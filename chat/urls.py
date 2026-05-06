from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('select-user/', views.select_user, name='select_user'),
    path('chat/', views.chat_room, name='chat_room'),
    path('clear-chat/', views.clear_chat, name='clear_chat'),
]