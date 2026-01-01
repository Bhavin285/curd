from django.db import models

# Create your models here.
class Student(models.Model):
    first_name =models.CharField(max_length=20)
    age = models.IntegerField()
    mark = models.IntegerField()
    email = models.EmailField()
    image = models.ImageField(upload_to='stu_profile')