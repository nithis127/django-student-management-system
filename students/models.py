from django.db import models


class Student(models.Model):
    student_id = models.CharField(max_length=20, primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    academic_year = models.CharField(max_length=20)
    admission_date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.student_id} - {self.first_name} {self.last_name}"