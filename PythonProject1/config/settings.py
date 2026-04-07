from celery.schedules import crontab


CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'

CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'

from datetime import timedelta

CELERY_BEAT_SCHEDULE = {
    'weekly-digest': {
        'task': 'myapp.tasks.weekly_news_digest',
        'schedule': timedelta(weeks=1),  # Каждую неделю
        # Или точное время (понедельник 8:00):
        # 'schedule': crontab(hour=8, minute=0, day_of_week=1),
    },
}

