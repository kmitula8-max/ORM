from django.contrib import admin
from .models import CourseRegistration

class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ('cid', 'student_name', 'course_name',
                    'department', 'duration', 'fees', 'email')

admin.site.register(CourseRegistration, CourseRegistrationAdmin)