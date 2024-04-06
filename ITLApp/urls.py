from django.contrib import admin
from django.urls import path
from .views import login_view, register_view, sample_page, welcome_admin, return_addcourse, add_course, remove_course, return_attendance, update_attendance, logout, get_students, remove_student, return_addteacher, add_teacher, return_adddepartment, return_addassignment, add_assignment, remove_department, remove_assignment, remove_teacher, return_cgpa, update_cgpa, return_addmaterial, add_material, return_seematerial, see_material

urlpatterns = [
    path('', login_view, name = 'login'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('sample/', sample_page, name='sample_page'),
    path('sample_page/', sample_page, name='sample_page'),
    path('welcome_admin/', welcome_admin, name='welcome_admin'),
    path('return_addcourse/', return_addcourse, name='return_addcourse'),
    path('return_attendance/', return_attendance, name='return_attendance'),
    path('return_cgpa/', return_cgpa, name='return_cgpa'),
    path('return_addteacher/', return_addteacher, name='return_addteacher'),
    path('return_adddepartment/', return_adddepartment, name='return_adddepartment'),
    path('return_addassignment/', return_addassignment, name='return_addassignment'),
    path('return_addmaterial/', return_addmaterial, name='return_addmaterial'),
    path('return_seematerial/', return_seematerial, name='return_seematerial'),
    path('get_students/', get_students, name='get_students'),
    path('add_course/', add_course, name='add_course'),
    path('add_teacher/', add_teacher, name='add_teacher'),
    path('add_assignment/', add_assignment, name='add_assignment'),
    path('add_material/', add_material, name='add_material'),
    path('see_material/', see_material, name='see_material'),
    path('remove_course/<str:course_name>/', remove_course, name='remove_course'),
    path('remove_student/<int:user>/', remove_student, name='remove_student'),
    path('remove_teacher/<int:teacher_id>/', remove_teacher, name='remove_teacher'),
    path('remove_department/<int:department_id>/', remove_department, name='remove_department'),
    path('remove_assignment/<int:assignment_id>/', remove_assignment, name='remove_assignment'),
    path('update_attendance/', update_attendance, name='update_attendance'),
    path('update_cgpa/', update_cgpa, name='update_cgpa'),
    path('logout/', logout, name='logout')
]
