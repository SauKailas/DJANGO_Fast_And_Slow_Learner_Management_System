from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    branch = models.CharField(max_length=100)
    semester = models.IntegerField()
    cgpa = models.FloatField()
    attendance = models.IntegerField(default=0, null=True, blank=True)

    @property
    def is_fast_learner(self):
        return self.cgpa > 8
    
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    no_credits = models.IntegerField()
    min_cgpa = models.FloatField()
    duration = models.IntegerField()
    number_of_students = models.IntegerField(default=0)

    def __str__(self):
        return self.course_name

class Department(models.Model):
    department_name = models.CharField(max_length=100)
    budget = models.IntegerField(default=0)

    def __str__(self):
        return self.department_name

class Teacher(models.Model):
    teacher_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    department_name = models.ForeignKey(Department, on_delete=models.CASCADE)
    course_name = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.teacher_name
    
class Assignment(models.Model):
    title = models.CharField(max_length=100)
    course_name = models.ForeignKey('Course', on_delete=models.CASCADE)
    deadline = models.DateField()

    def __str__(self):
        return self.title

class ReferenceMaterial(models.Model):
    book_title = models.CharField(max_length=200)
    course_name = models.ForeignKey(Course, on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    publication_date = models.DateField()
    link = models.URLField()
    description = models.TextField(blank=True, null=True)
