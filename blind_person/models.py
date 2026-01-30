from django.db import models
from user.models import User

# Create your models here.
class Blind(models.Model):
    blind_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    age = models.IntegerField()
    gender = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone_number = models.CharField(max_length=45)
    image = models.CharField(max_length=500)
    # user_id = models.IntegerField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    latitude = models.CharField(max_length=45)
    longitude = models.CharField(max_length=45)
    blind_no = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'blind'

