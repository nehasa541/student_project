from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    address = models.TextField()
    age = models.PositiveIntegerField()
    course = models.CharField(max_length=100)
    profile_picture = models.ImageField(
        upload_to='profiles/'
    )

    def __str__(self):
        return self.full_name