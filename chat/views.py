from django.shortcuts import render, redirect
from .models import Message
from django.views.decorators.http import require_POST

# Create your views here.

def home(request):
    return render(request, 'home.html')

def select_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        if username in ['Ishwor', 'Salina']:
            request.session['chat_username'] = username
            return redirect('chat_room')

    return render(request, 'chat/select_user.html')


def chat_room(request):
    username = request.session.get('chat_username')

    if not username:
        return redirect('select_user')
    
    messages = Message.objects.all()

    return render(request, 'chat/room.html', {
        'username': username,
        'messages': messages
    })

@require_POST
def clear_chat(request):
    Message.objects.all().delete()
    return redirect('chat_room')