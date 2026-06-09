from django.shortcuts import render, get_object_or_404
from .models import Bb
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def index(request):
    bbs = Bb.objects.all()
    return render(request, 'bboard/index.html', {'bbs': bbs})

def detail(request, pk):
    bb = get_object_or_404(Bb, pk=pk)
    return render(request, 'bboard/detail.html', {'bb': bb})


def active_users_api(request):
    active_users = User.objects.filter(is_active=True)

    users_data = []
    for user in active_users:
        users_data.append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'date_joined': user.date_joined.strftime('%Y-%m-%d %H:%M:%S'),
            'is_staff': user.is_staff
        })

    return JsonResponse(users_data, safe=False, json_dumps_params={'ensure_ascii': False})


def show_users(request):
    messages.success(request, 'Данные успешно загружены из базы!')


    return render(request, 'bboard/users_list.html')