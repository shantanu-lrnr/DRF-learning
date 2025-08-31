from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    phone = models.PositiveIntegerField()

    def __str__(self):
        return self.name