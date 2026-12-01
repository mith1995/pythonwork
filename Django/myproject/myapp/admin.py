from django.contrib import admin
from myapp.models import *

# Register your models here.
class StudentView(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'age']

class ProductView(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'qty']

class EmployeeView(admin.ModelAdmin):
    list_display = ['id', 'name', 'gender', 'dob', 'join_date']

admin.site.register(Student, StudentView)
admin.site.register(Product, ProductView)
admin.site.register(Employee, EmployeeView)