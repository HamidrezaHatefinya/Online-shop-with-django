from bucket import bucket
from celery import shared_task


# TODO: can be async
def get_all_bucket_objects(self):
    result = bucket.get_objects()
    return result



# TODO: can be async
#@shared_task
def delete_object_task(key):
    bucket.delete_object(key)


# TODO: can be async
#@shared_task
def download_object_task(key):
    bucket.download_object(key)