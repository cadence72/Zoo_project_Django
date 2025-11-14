from django.db import models

# Create your models here.
class animals(models.Model):
    animal_name=models.CharField(max_length=40)
    donated_by=models.CharField(max_length=40)
    age=models.IntegerField()
    care_taker=models.CharField()
    donated_year=models.IntegerField()
