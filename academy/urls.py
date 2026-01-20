from django.urls import path
from . import views

app_name = "academy"

urlpatterns = [
    path("students/", views.student_list, name="student_list"),
    path("courses/", views.course_list, name="course_list"),
    path("trainers/", views.trainer_list, name="trainer_list"),

]
