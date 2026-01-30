from django.db import models

# Create your models here.
class PoliceStation(models.Model):
    policestation_id = models.AutoField(primary_key=True)
    phone_no = models.CharField(max_length=45)
    policestation_name = models.CharField(max_length=45)
    place = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    password = models.CharField(max_length=45)


    class Meta:
        managed = False
        db_table = 'police_station'

