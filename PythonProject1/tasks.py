from celery import shared_task
from django.core.mail import send_mail
from .models import News, Subscriber

@shared_task
def send_news_notification(news_id):
    try:
        news = News.objects.get(id=news_id)
        subscribers = Subscriber.objects.filter(is_active=True)

        for subscriber in subcribers:
            send_mail(
                subject=f'Новая новость: {news.title}',
                message=f'{news.content}\n\nПодробнее: http://yoursite.com/news/{news.id}',
                from_email='noreply@yoursite.com',
                recipient_list=[subscriber.email],
                fail_silently=False,
            )
    except News.DoesNotExist:
        pass

@shared_task
def weekly_news_digest():
    from datetime import datetime, timedelta
    from django.utils import timezone

    week_ago = timezone.now() - timedelta(days=7)
    recent_news = News.objects.filter(created_at__gte=week_ago)

    subcribers = Subscriber.objects.filter(is_active=True)

    for subscriber in subscribers:
        news_list = '\n'.join([f'- {news.title}: http://yoursite.com/news/{news.id}' for news in recent_news])
        send_mail(
            subject='Еженедельная подборка новостей',
            message=f'Последние новости за неделю:\n\n{news_list}',
            from_email='noreply@yoursite.com',
            recipient_list=[subscriber.email],
            fail_silently=False,
        )
