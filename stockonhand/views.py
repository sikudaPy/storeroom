from django.http import HttpResponse
from .tasks import sample_task
from storeroom.celery import debug_task, app
from celery.result import AsyncResult

def test(request):

    #Debug request
    idM = debug_task.delay()
    resM = AsyncResult(idM, app)

    id = sample_task.delay()
    res = AsyncResult(id, app)
    return HttpResponse("Processing..."+id.task_id+" status=")
