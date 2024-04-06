from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Student, Course, Teacher, Department, Assignment, ReferenceMaterial

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'password1', 'password2')

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('branch', 'semester', 'cgpa')

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_name', 'no_credits', 'min_cgpa', 'duration']

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['department_name', 'budget']

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['teacher_name', 'email', 'department_name', 'course_name']

class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'course_name', 'deadline']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'})
        }

class ReferenceMaterialForm(forms.ModelForm):
    class Meta:
        model = ReferenceMaterial
        fields = ['book_title', 'course_name', 'author', 'publication_date', 'link', 'description']
        widgets = {
            'publication_date': forms.DateInput(attrs={'type': 'date'}),
        }