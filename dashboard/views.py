import subprocess
import json
from django.shortcuts import render
from django.http import JsonResponse
from .models import Review, Competitor, SocialPost


def index(request):
    """Главная страница админки"""
    return render(request, 'dashboard.html')


def get_analytics_data(request):
    """API для фронтенда: отдает статистику в JSON формате"""

    # 1. Статистика тональности
    total = Review.objects.count()
    if total == 0:
        positive = negative = 0
    else:
        positive = round((Review.objects.filter(sentiment='positive').count() / total) * 100)
        negative = round((Review.objects.filter(sentiment='negative').count() / total) * 100)

    # 2. Конкуренты (мы добавим себя вручную для графика)
    competitors_data = list(Competitor.objects.all().values('name', 'rating'))
    # Добавляем "Нас" в список для сравнения
    competitors_data.insert(0, {'name': 'Мы (Инновационный)', 'rating': 3.7})

    # 3. Последние отзывы
    reviews_qs = Review.objects.all().order_by('-created_at')[:5]
    reviews_list = [
        {
            'user': r.user_name,
            'text': r.text,
            'source': r.source,
            'sentiment': r.sentiment,
            'date': r.created_at.strftime("%d %b %H:%M")
        } for r in reviews_qs
    ]

    # 4. Топ посты (используем заглушки, если нет в БД)
    if not SocialPost.objects.exists():
        posts = [
            {'img': 'https://picsum.photos/seed/college1/300/200', 'likes': 245, 'comments': 32},
            {'img': 'https://picsum.photos/seed/college2/300/200', 'likes': 189, 'comments': 15},
        ]
    else:
        posts = list(SocialPost.objects.all().order_by('-likes').values('img', 'likes', 'comments')[:3])

    return JsonResponse({
        'competitors': competitors_data,
        'sentiment': {'positive': positive, 'negative': negative},
        'reviews': reviews_list,
        'topPosts': posts
    })


def deploy_to_github(request):
    """
    Симуляция отправки изменений в GitHub.
    В реальном продакшене это делается через Webhooks, 
    но для админки можно вызвать git push.
    """
    try:
        # ВНИМАНИЕ: Для работы subprocess на сервере нужны настроенные SSH ключи
        # result = subprocess.run(['git', 'add', '.'], capture_output=True, text=True)
        # result = subprocess.run(['git', 'commit', '-m', '"Update analytics dashboard"'], capture_output=True, text=True)
        # result = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True)

        # Для демо просто вернем успех
        return JsonResponse({'status': 'success', 'message': 'Изменения отправлены в GitHub'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)