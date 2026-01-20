from django.contrib import admin
from.models import Trainer,Course,Student

# Register your models here.
class TrainerAdmin(admin.ModelAdmin):
    list_display = ("id","first_name", "last_name", "email", "expertise")
    search_fields = ("first_name", "last_name", "expertise")
    search_help_text = "Search By: First Name, Last Name, Expertise"
    ordering = ["id"]

class CourseAdmin(admin.ModelAdmin):
    list_display = ("id","course_name", "duration","description","trainer")
    search_fields = ["course_name","trainer__first_name","trainer__last_name",]
    ordering = ["id"]
    search_help_text ="Search By: Course Name, First Name, Last Name"


class StudentAdmin(admin.ModelAdmin):
     list_display = ("id","first_name", "last_name", "enrolled_course","get_trainer", "is_active")
     ordering = ["id"]
     search_fields = ["first_name", "last_name"]
     search_help_text ="Search By: First Name, Last Name"


     # Created New Fucntion here who can add the Trainer name in the Student table currosponding to the Enrolled course

     def get_trainer(self, obj):
         if obj.enrolled_course and obj.enrolled_course.trainer:
             return obj.enrolled_course.trainer.first_name
         return "No Trainer"

     get_trainer.short_description = "Trainer"




# I have Registered all the models here
admin.site.register(Trainer,TrainerAdmin)
admin.site.register(Course,CourseAdmin)
admin.site.register(Student,StudentAdmin)
