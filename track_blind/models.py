from django.db import models
from blind_person.models import Blind

# Create your models here.
class TrackBlind(models.Model):
    track_id = models.AutoField(primary_key=True)
    track = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=45)
    track_blindcol = models.CharField(max_length=45)
    # blind_id = models.IntegerField()
    blind=models.ForeignKey(Blind,on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'track_blind'
