from django.db import models

# Create your models here.
class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=45)
    d_o_b = models.DateField(db_column='D_O_B')  # Field name made lowercase.
    address = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    region = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    phone_number = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    image = models.CharField(max_length=500)
    password = models.CharField(max_length=45)
    state = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'user'
