from django.db import models
from materials.models import MaterialModel
from rooms.models import RoomModel

# Create your models here.
class RoomMaterialMovementsModel(models.Model):
    fWork = models.BooleanField(default=False) 
    date = models.DateField(null=True)
    direction = models.IntegerField()  #-1, 0 , 1
    material = models.ForeignKey(MaterialModel, on_delete = models.CASCADE)
    room = models.ForeignKey(RoomModel, on_delete = models.CASCADE)
    count = models.DecimalField(max_digits=15, decimal_places=0, default=0)


class RoomMaterialRestsModel(models.Model): 
    date = models.DateField()  
    material = models.ForeignKey(MaterialModel, on_delete = models.CASCADE)
    room = models.ForeignKey(RoomModel, on_delete = models.CASCADE)
    count = models.DecimalField(max_digits=15, decimal_places=0, default=0)