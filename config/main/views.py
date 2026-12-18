
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test

from .models import Course, Student
from .forms import CourseForm, StudentForm


# Faqat admin ishlata oladi
def admin_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_staff,
        login_url='/admin/login/'
    )(view_func)


# HOME - Barcha kurslar
def home(request):
    courses = Course.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'courses': courses
    })


# DETAIL - Kurs va uning studentlari
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    students = course.students.all()

    return render(request, 'course_detail.html', {
        'course': course,
        'students': students
    })


# CREATE - Kurs qo'shish
@admin_required
def course_create(request):
    form = CourseForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, "Kurs muvaffaqiyatli qo'shildi!")
            return redirect('home')

    return render(request, 'course_form.html', {
        'form': form,
        'title': "Kurs qo'shish"
    })


# UPDATE - Kursni tahrirlash
@admin_required
def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, "Kurs yangilandi!")
            return redirect('course_detail', pk=course.pk)

    return render(request, 'course_form.html', {
        'form': form,
        'title': "Kursni tahrirlash"
    })


# DELETE - Kursni o'chirish
@admin_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        messages.success(request, "Kurs o'chirildi!")
        return redirect('home')

    return render(request, 'delete.html', {
        'object': course,
        'title': "Kursni o'chirish"
    })


# CREATE - Student qo'shish
@admin_required
def student_create(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            student = form.save()
            messages.success(request, "Student qo'shildi!")
            return redirect('course_detail', pk=student.course.pk)

    return render(request, 'student_form.html', {
        'form': form,
        'title': "Student qo'shish"
    })


# UPDATE - Studentni tahrirlash
@admin_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)

    if request.method == 'POST':
        if form.is_valid():
            student = form.save()
            messages.success(request, "Student yangilandi!")
            return redirect('course_detail', pk=student.course.pk)

    return render(request, 'student_form.html', {
        'form': form,
        'title': "Studentni tahrirlash"
    })


# DELETE - Studentni o'chirish
@admin_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    course_id = student.course.pk

    if request.method == 'POST':
        student.delete()
        messages.success(request, "Student o'chirildi!")
        return redirect('course_detail', pk=course_id)

    return render(request, 'delete.html', {
        'object': student,
        'title': "Studentni o'chirish"
    })
