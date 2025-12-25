from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    course = models.CharField(max_length=50)

    def __str__(self) -> str:
        return f"{self.name} ({self.course})"
