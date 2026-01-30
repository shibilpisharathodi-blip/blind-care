from django.db import models
from user.models import User
# Create your models here.
class Family(models.Model):
    family_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=45)
    phone_no = models.CharField(max_length=45)
    relation = models.CharField(max_length=45)
    image = models.CharField(max_length=500)
    # user_id = models.IntegerField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)



    class Meta:
        managed = False
        db_table = 'family'
