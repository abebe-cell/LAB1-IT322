from django.db import models

# Kinahanglan nimo i-define ang Student class diri
class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name