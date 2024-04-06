from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from .forms import StudentForm, CustomUserCreationForm, CourseForm, TeacherForm, DepartmentForm, AssignmentForm, ReferenceMaterialForm
from .models import Student, Course, Teacher, Department, Assignment, ReferenceMaterial
from django.contrib.auth import authenticate, login
from django.db.models import Case, When, Value, BooleanField
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        if user_type == 'student':
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid():
                username = form.cleaned_data.get('username')
                password = form.cleaned_data.get('password')
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request, user)
                    if user.student:
                        student = get_object_or_404(Student, user=user)
                        student_cgpa = student.cgpa
                        student_branch = student.branch
                        student_semester = student.semester
                        student_attendance = student.attendance
                        weighted_avg = student_attendance * 0.05 + student_cgpa * 0.5
                        if weighted_avg >= 8:
                            learner_type = "FAST LEARNER"
                        else:
                            learner_type = "SLOW LEARNER"
                        # course_list = Course.objects.all()
                        # assignments = Assignment.objects.all()
                        course_list = Course.objects.filter(min_cgpa__lte=weighted_avg)
                        assignments = Assignment.objects.filter(course_name__in=course_list)  
                        references = ReferenceMaterial.objects.all() 
                        context = {
                            'username' : username,
                            'student_cgpa' : student_cgpa,
                            'student_branch' : student_branch,
                            'student_semester' : student_semester,
                            'student_attendance' : student_attendance,
                            'course_list' : course_list,
                            'learner_type' : learner_type,
                            'weighted_avg' : weighted_avg,
                            'assignments' : assignments,
                            'references' : references
                        }
                        return render(request, 'sample_page.html', context)
                    else:
                        return redirect('welcome_admin')
        elif user_type == 'admin':
            pin = request.POST.get('pin')
            if pin == '12345':
                return redirect('welcome_admin')
            else:
                error_message = 'Invalid PIN'
                return render(request, 'login.html', {'error_message': error_message})
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        student_form = StudentForm(request.POST)
        if user_form.is_valid() and student_form.is_valid():
            user = user_form.save()
            student = student_form.save(commit=False)
            student.user = user
            student.save()
            login(request, user)
            return redirect('login')
    else:
        user_form = CustomUserCreationForm()
        student_form = StudentForm()
    return render(request, 'register.html', {'user_form': user_form, 'student_form': student_form})

def sample_page(request):
    return render(request, 'sample_page.html')

def welcome_admin(request):
    courses = Course.objects.all()
    students = Student.objects.all()
    assignments = Assignment.objects.all()
    for course in courses:
        enrolled_students_count = sum(1 for student in students if student.attendance * 0.05 + student.cgpa * 0.5 >= course.min_cgpa)
        course.number_of_students = enrolled_students_count
    return render(request, 'welcome_admin.html', {'courses': courses, 'assignments' : assignments})

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('welcome_admin')
    else:
        form = CourseForm()
    return render(request, 'add_course.html', {'form': form})

def return_addcourse(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('welcome_admin')
    else:
        form = CourseForm()
    return render(request, 'add_course.html', {'form': form})

def add_teacher(request):
    if request.method == 'POST':
        form = Teacher(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_teacher')
    else:
        form = Teacher()
        teachers = Teacher.objects.all()
        return render(request, 'add_teacher.html', {'form': form, 'teachers' : teachers})

def return_addteacher(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('welcome_admin')
    else:
        form = TeacherForm()
    teachers = Teacher.objects.all()
    return render(request, 'add_teacher.html', {'form': form, 'teachers' : teachers})

def see_material(request):
    materials = ReferenceMaterial.objects.all()
    return render(request, 'see_material.html', {'materials' : materials})

def return_seematerial(request):
    materials = ReferenceMaterial.objects.all()
    return render(request, 'see_material.html', {'materials' : materials})

def add_material(request):
    if request.method == 'POST':
        form = ReferenceMaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_material')
    else:
        form = ReferenceMaterialForm()
        materials = ReferenceMaterial.objects.all()
        return render(request, 'add_material.html', {'form': form, 'materials' : materials})

def return_addmaterial(request):
    if request.method == 'POST':
        form = ReferenceMaterialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_material')
        else:
            materials = ReferenceMaterial.objects.all()
            return render(request, 'add_material.html', {'form': form, 'materials': materials})
    else:
        form = ReferenceMaterialForm()
        materials = ReferenceMaterial.objects.all()
        return render(request, 'add_material.html', {'form': form, 'materials' : materials})

def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('welcome_admin')
    else:
        form = DepartmentForm()
    departments = Department.objects.all()
    assignments = Assignment.objects.all()
    return render(request, 'add_department.html', {'form': form, 'departments' : departments, 'assignments' : assignments})

def return_adddepartment(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('welcome_admin')
    else:
        form = DepartmentForm()
    departments = Department.objects.all()
    assignments = Assignment.objects.all()
    return render(request, 'add_department.html', {'form': form, 'departments' : departments, 'assignments' : assignments})

def add_assignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_assignment')
    else:
        form = AssignmentForm()
    assignments = Assignment.objects.all()
    return render(request, 'add_assignment.html', {'form': form, 'assignments' : assignments})

def return_addassignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_assignment')
    else:
        form = AssignmentForm()
    assignments = Assignment.objects.all()
    return render(request, 'add_assignment.html', {'form': form, 'assignments' : assignments})

def return_attendance(request):
    students = Student.objects.all()
    return render(request, 'update_attendance.html', {'students' : students})

def return_cgpa(request):
    students = Student.objects.all()
    return render(request, 'update_cgpa.html', {'students' : students})

def get_students(request):
    all_students = Student.objects.all()
    fast_learners = []
    slow_learners = []
    for student in all_students:
        weighted_avg = student.attendance * 0.05 + student.cgpa * 0.5
        if weighted_avg >= 8.0:
            fast_learners.append(student)
        else:
            slow_learners.append(student)
    return render(request, 'student_lists.html', {'fast_learners': fast_learners, 'slow_learners': slow_learners})

def remove_course(request, course_name):
    if request.method == 'POST':
        try:
            course = Course.objects.get(course_name=course_name)
            course.delete()
            return redirect('welcome_admin')
        except Course.DoesNotExist:
            pass
    return redirect('some_other_page')

def remove_student(request, user_id):
    if request.method == 'POST':
        try:
            student = Student.objects.get(user_id=user_id)
            student.delete()
            return redirect('welcome_admin')
        except Student.DoesNotExist:
            pass
    return redirect('some_other_page')

def remove_department(request, department_id):
    if request.method == 'POST':
        try:
            department = Department.objects.get(id=department_id)
            department.delete()
            return redirect('welcome_admin')
        except Department.DoesNotExist:
            pass
    return redirect('some_other_page')

def remove_assignment(request, assignment_id):
    if request.method == 'POST':
        try:
            assignment = Assignment.objects.get(id=assignment_id)
            assignment.delete()
            return redirect('welcome_admin')
        except Assignment.DoesNotExist:
            pass
    return redirect('some_other_page')

def remove_teacher(request, teacher_id):
    if request.method == 'POST':
        try:
            assignment = Teacher.objects.get(id=teacher_id)
            assignment.delete()
            return redirect('welcome_admin')
        except Teacher.DoesNotExist:
            pass
    return redirect('some_other_page')

def student_dashboard(request):
    student = request.user.student
    student_attendance = student.attendance
    student_cgpa = student.cgpa
    weighted_avg = student_attendance * 0.05 + student_cgpa * 0.5
    if weighted_avg >= 8:
        learner_type = "FAST LEARNER"
    else:
        learner_type = "SLOW LEARNER"
    assignments = Assignment.objects.all()
    context = {
        'student_name': student.user.username,
        'branch' : student.branch,
        'semester' : student.semester,
        'cgpa' : student.cgpa,
        'attendance' : student_attendance,
        'learner_type' : learner_type,
        'weighted_avg' : weighted_avg,
        'assignments' : assignments
    }
    return render(request, 'sample_page.html', context)

def update_attendance(request):
    if request.method == 'POST':
        student_ids = request.POST.getlist('student_id')
        new_attendances = request.POST.getlist('attendance')
        for student_id, new_attendance in zip(student_ids, new_attendances):
            student = Student.objects.get(pk=student_id)
            student.attendance = new_attendance
            student.save()
        return redirect('update_attendance')
    else:
        students = Student.objects.all()
        context = {'students': students}
        return render(request, 'update_attendance.html', context)

def update_cgpa(request):
    if request.method == 'POST':
        student_ids = request.POST.getlist('student_id')
        new_cgpa_strings = request.POST.getlist('cgpa')
        for student_id, new_cgpa_string in zip(student_ids, new_cgpa_strings):
            student = Student.objects.get(pk=student_id)
            new_cgpa = float(new_cgpa_string)
            student.cgpa = new_cgpa
            student.save()
        return redirect('update_cgpa')
    else:
        students = Student.objects.all()
        context = {'students': students}
        return render(request, 'update_cgpa.html', context)
    
def logout(request):
    return redirect('http://127.0.0.1:5002/')