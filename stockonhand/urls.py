from django.urls import path
from . import views

urlpatterns = [
    path("storeroom/test/", views.test),
    path("storeroom/test/update/<pk>/", views.update),
]