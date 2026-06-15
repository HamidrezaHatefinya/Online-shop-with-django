from celery import Celery
from datetime import timedelta
import os


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Shop.settings")

celery_app = Celery("Shop")
celery_app.autodiscover_tasks() # tasks.py

#TODO: celery
#"amqp://username:password@locakhost:portname" in real project
celery_app.conf.broker_url = "amqp://"
celery_app.conf.result_backend = "rpc://"
celery_app.conf.task_serializer = "json"
celery_app.conf.result_serializer = "pickle"
celery_app.conf.accept_content = ["json", "pickle"]
celery_app.conf.result_expires = timedelta(days=1)
celery_app.conf.worker_prefetch_multiplier = 1
celery_app.conf.task_always_eager = False



