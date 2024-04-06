from django.contrib import admin
from .models import Student, Course, Teacher, Department, Assignment, ReferenceMaterial

# Register your models here
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Department)
admin.site.register(Assignment)
admin.site.register(ReferenceMaterial)