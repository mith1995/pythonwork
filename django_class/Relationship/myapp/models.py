from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=20)
    price = models.FloatField()
    qty = models.IntegerField()
    image = models.ImageField(upload_to="image", default="test.png")



class Publisher(models.Model):
    name = models.CharField()

class Author(models.Model):
    name = models.CharField()

class Book(models.Model):
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    author = models.ManyToManyField(Author)
    name= models.CharField(max_length=30)
    price = models.FloatField()
    page_count = models.IntegerField()
    publish_date = models.DateField()
    language = models.CharField()
    
