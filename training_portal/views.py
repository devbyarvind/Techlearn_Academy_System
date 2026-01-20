from django.shortcuts import render
from academy.models import Trainer, Course, Student

def home(request):
    trainer_count = Trainer.objects.count()
    course_count = Course.objects.count()
    student_count = Student.objects.count()

    context = {
        'trainer_count': trainer_count,
        'course_count': course_count,
        'student_count': student_count,
    }

    return render(request, 'home.html', context)
