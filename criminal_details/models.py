from django.db import models
from police_station.models import PoliceStation
# Create your models here.
class CriminalDetail(models.Model):
    criminal_id = models.AutoField(primary_key=True)
    image = models.CharField(max_length=500)
    name = models.CharField(max_length=45)
    # policestation_id = models.IntegerField()
    policestation = models.ForeignKey(PoliceStation, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'criminal_detail'
