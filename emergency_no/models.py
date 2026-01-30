from django.db import models
from police_station.models import PoliceStation

# Create your models here.
class EmergencyNo(models.Model):
    emergency_id = models.AutoField(primary_key=True)
    emergency_no = models.IntegerField()
    # policestation_id = models.IntegerField()
    policestation=models.ForeignKey(PoliceStation,on_delete=models.CASCADE)


    class Meta:
        managed = False
        db_table = 'emergency_no'

