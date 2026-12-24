from django.contrib import admin
from .models import RoomMaterialMovementsModel,RoomMaterialRestsModel

# Register your models here.
#admin.site.register(RoomMaterialMovementsModel)
#admin.site.register(RoomMaterialRestsModel)

class RoomMaterialMovementsModelAdmin(admin.ModelAdmin):
  list_display = ("fWork", "date", "material", "room", "count")
  list_filter = ('fWork', 'date','material', 'room')
admin.site.register(RoomMaterialMovementsModel, RoomMaterialMovementsModelAdmin)

class RoomMaterialRestsModelAdmin(admin.ModelAdmin):
  list_display = ("date", "material", "room", "count")
  list_filter = ('date','material', 'room')
admin.site.register(RoomMaterialRestsModel, RoomMaterialRestsModelAdmin)
