from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_id',
        'first_name',
        'last_name',
        'email',
        'course',
        'department',
        'status',
    )

    search_fields = (
        'student_id',
        'first_name',
        'last_name',
        'email',
    )

    list_filter = (
        'gender',
        'course',
        'department',
        'academic_year',
        'status',
    )

    ordering = ('student_id',)