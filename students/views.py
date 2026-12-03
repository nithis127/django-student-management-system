from django.shortcuts import render
from .models import Student
from django.core.paginator import Paginator
from django.db.models import Q


def dashboard(request):
    total_students = Student.objects.count()

    active_students = Student.objects.filter(
        status='Active'
    ).count()

    graduated_students = Student.objects.filter(
        status='Graduated'
    ).count()

    on_leave_students = Student.objects.filter(
        status='On Leave'
    ).count()

    context = {
        'total_students': total_students,
        'active_students': active_students,
        'graduated_students': graduated_students,
        'on_leave_students': on_leave_students,
    }

    return render(request, 'students/dashboard.html', context)

def student_list(request):
    search_query = request.GET.get('search', '')
    course_filter = request.GET.get('course', '')
    department_filter = request.GET.get('department', '')
    status_filter = request.GET.get('status', '')

    students = Student.objects.all()

    # Search functionality
    if search_query:
        students = students.filter(
            Q(student_id__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    # Course filter
    if course_filter:
        students = students.filter(course=course_filter)

    # Department filter
    if department_filter:
        students = students.filter(department=department_filter)

    # Status filter
    if status_filter:
        students = students.filter(status=status_filter)

    students = students.order_by('student_id')

    # Pagination
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Dropdown options
    courses = Student.objects.values_list(
        'course', flat=True
    ).distinct().order_by('course')

    departments = Student.objects.values_list(
        'department', flat=True
    ).distinct().order_by('department')

    statuses = Student.objects.values_list(
        'status', flat=True
    ).distinct().order_by('status')

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'courses': courses,
        'departments': departments,
        'statuses': statuses,
        'course_filter': course_filter,
        'department_filter': department_filter,
        'status_filter': status_filter,
    }

    return render(request, 'students/student_list.html', context)