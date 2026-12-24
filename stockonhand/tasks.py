# from celery import shared_task

# @shared_task
# def add(x, y):
#     return x + y

from celery import shared_task
from celery.utils.log import get_task_logger
from time import sleep

logger = get_task_logger(__name__)


@shared_task()
def sample_task():
    sleep(1)
    logger.info("The sample task just ran.")
    return 1