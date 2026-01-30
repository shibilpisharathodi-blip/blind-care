from django.db import models
from blind_person.models import Blind
# Create your models here.
class Alert(models.Model):
    alert_id = models.AutoField(primary_key=True)
    alert = models.CharField(max_length=45)
    # blind_id = models.IntegerField()
    blind=models.ForeignKey(Blind,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'alert'

