from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=15)
    age = models.IntegerField()


class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.FloatField()
    qty = models.IntegerField()
    sku = models.CharField()

class Employee(models.Model):
    GENDER_CHOICE = [
        (False, 'Male'),
        (True, 'Female')
    ]
    name = models.CharField(max_length=30)
    dob = models.DateField()
    join_date = models.DateField()
    gender = models.BooleanField(choices=GENDER_CHOICE, default=False, help_text="0: male, 1: female")
    salary = models.FloatField()