from django.db import models
from police_station.models import PoliceStation
# Create your models here.
class Instruction(models.Model):
    instruction_id = models.AutoField(primary_key=True)
    instruction = models.CharField(max_length=45)
    # policestation_id = models.IntegerField()
    policestation=models.ForeignKey(PoliceStation,on_delete=models.CASCADE)


    class Meta:
        managed = False
        db_table = 'instruction'
