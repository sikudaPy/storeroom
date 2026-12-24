from django.db import models
import uuid

class RoomModel(models.Model):
    uuid = models.UUIDField(primary_key=True, default=uuid.uuid4)
    title = models.CharField(max_length=150)
                             
    def __str__(self):
        return f"{self.title}"                             
    
