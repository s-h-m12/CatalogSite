from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Game, Category
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def get_categories():
    """Вспомогательная функция для получения всех категорий"""
    return Category.objects.all()


def game_list(request):
    """Главная страница - список всех игр"""
    games = Game.objects.all().select_related('category')
    games = games.order_by('-id')

    context = {
        'games': games,
        'categories': get_categories(),
        'title': 'Все игры'
    }
    return render(request, 'game_list.html', context)


def category_filter(request, category_id):
    """Фильтр игр по категории"""
    category = get_object_or_404(Category, id=category_id)
    games = Game.objects.filter(category=category).select_related('category')

    context = {
        'games': games,
        'category': category,
        'categories': get_categories(),
        'title': f'Игры в категории: {category.category}'
    }
    return render(request, 'game_list.html', context)


def search(request):
    """Поиск игр по названию"""
    query = request.GET.get('q', '').strip()
    games = Game.objects.all()

    if query:
        games = games.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        ).select_related('category')

    context = {
        'games': games,
        'query': query,
        'categories': get_categories(),
        'title': f'Результаты поиска: {query}' if query else 'Поиск игр'
    }
    return render(request, 'game_list.html', context)


def register(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Автоматически входим после регистрации
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('game_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки ниже.')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def profile(request):
    """Профиль пользователя"""
    return render(request, 'profile.html')