from django.db import models

class FacultyModel(models.Model):
    faculty_name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)

    def __str__(self):
        return self.faculty_name

class DepartmentModel(models.Model):
    dept_name = models.CharField(max_length=100)
    dept_head = models.CharField(max_length=100)
    description = models.CharField(max_length=100)

    def __str__(self):
        return self.dept_name

class SubjectModel(models.Model):
    subject_code = models.CharField(max_length=100)
    subject_name = models.CharField(max_length=100)
    credits = models.IntegerField()

    def __str__(self):
        return self.subject_name

class StudentModel(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    admission_date = models.DateField()
    image = models.ImageField(upload_to='media/imgs')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"