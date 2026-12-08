from django.db import models

class CourseRegistration(models.Model):
    cid = models.CharField(max_length=20, primary_key=True)
    student_name = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    duration = models.IntegerField()
    fees = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.student_name