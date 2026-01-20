from django.db import models

# Create your models here.

class Trainer(models.Model):
    first_name=models.CharField(max_length=25)
    last_name=models.CharField(max_length=25)
    email=models.EmailField(unique=True)
    expertise=models.CharField(max_length=100,help_text="Example:Python,Django,Java,C,C++")
    trainer_photo=models.ImageField(upload_to="trainer_image/",null=True,blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}-{self.expertise}"

class Course(models.Model):
    course_name=models.CharField(max_length=100)
    description=models.CharField(max_length=250)
    duration=models.IntegerField(help_text="Duration in Month")
    course_image=models.ImageField(upload_to="course_image/",null=True,blank=True)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.course_name}"

class Student(models.Model):
    first_name=models.CharField(max_length=25)
    last_name=models.CharField(max_length=25)
    email=models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    enrolled_course=models.ForeignKey(Course, on_delete=models.SET_NULL,blank=True,null=True)

    def __str__(self):
        return f"{self.first_name}-{self.last_name}-{self.is_active}-{self.enrolled_course}"


