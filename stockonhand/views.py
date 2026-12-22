#from django.shortcuts import render
from django.http import HttpResponse
from .tasks import sample_task

# Create your views here.
def test(request):
    res = None
    sample_task.delay()
    return HttpResponse("All done-"+str(res))
