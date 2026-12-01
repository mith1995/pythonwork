from django.db import models

# Create your models here.
class Student(models.Model):
    roll_no = models.IntegerField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30, blank=True)
    # gender = models.fie