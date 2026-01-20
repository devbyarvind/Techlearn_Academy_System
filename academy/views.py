from django.shortcuts import render
from .models import Student, Course, Trainer


def student_list(request):
    students = Student.objects.all()
    context = {
        'student': students
    }
    return render(request, 'academy/students.html', context)

def course_list(request):
    course = Course.objects.all()
    context = {
        'course': course
    }
    return render(request, 'academy/course.html', context)

def trainer_list(request):
    trainer = Trainer.objects.all()
    context={
        "trainer":trainer
    }
    return render(request, 'academy/trainer.html', context)
