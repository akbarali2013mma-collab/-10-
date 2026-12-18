
from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kurs nomi")
    description = models.TextField(verbose_name="Kurs haqida")
    teacher = models.CharField(max_length=100, verbose_name="O'qituvchi")
    duration = models.CharField(max_length=50, verbose_name="Davomiyligi")
    image = models.URLField(blank=True, verbose_name="Rasm URL")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"


class Student(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )

    first_name = models.CharField(max_length=100, verbose_name="Ismi")
    last_name = models.CharField(max_length=100, verbose_name="Familiyasi")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(verbose_name="Email")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Studentlar"
