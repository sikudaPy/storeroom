from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from .tasks import sample_task
from storeroom.celery import debug_task, app
from celery.result import AsyncResult

def test(request):

    #Debug request
    idM = debug_task.delay()
    resM = AsyncResult(idM.id)

    id = sample_task.delay()
    res = AsyncResult(id.id)

    return render(request, 'index.html', 
        { 'context': "Processing..."+id.task_id+" status="+res.status, 
           'id_task': id.id, 
         })

    # return HttpResponse("Processing..."+id.task_id+" status="+res.status)

def update(request, pk):
    res = AsyncResult(pk)
    text = "<div>Status="+res.status+"</div>"
    return JsonResponse({
        "text": text,
        "status": res.status

        })