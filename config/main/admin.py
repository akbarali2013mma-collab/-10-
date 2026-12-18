
from django.contrib import admin
from .models import Course, Student


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher', 'duration', 'created_at')
    search_fields = ('name', 'teacher')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'course',
        'phone',
        'email'
    )
    list_filter = ('course',)
    search_fields = ('first_name', 'last_name', 'email')
