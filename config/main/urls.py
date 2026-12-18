
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('course/<int:pk>/', views.course_detail, name='course_detail'),

    path('course/create/', views.course_create, name='course_create'),
    path('course/<int:pk>/update/', views.course_update, name='course_update'),
    path('course/<int:pk>/delete/', views.course_delete, name='course_delete'),

    path('student/create/', views.student_create, name='student_create'),
    path('student/<int:pk>/update/', views.student_update, name='student_update'),
    path('student/<int:pk>/delete/', views.student_delete, name='student_delete'),
]
