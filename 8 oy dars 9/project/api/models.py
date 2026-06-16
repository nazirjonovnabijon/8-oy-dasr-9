from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Student(models.Model):

    full_name = models.CharField(max_length=255)
    age = models.IntegerField(default=0)
    course = models.ForeignKey(Course , on_delete=models.SET_NULL , null= True , related_name='students')
    image = models.ImageField(upload_to='images/' , null=True , blank=True)
    
    def __str__(self):
        return self.full_name
        

    
class Comment(models.Model):

    text = models.CharField(max_length=255)
    owner = models.ForeignKey(User , on_delete=models.SET_NULL , null=True)
    student = models.ForeignKey(Student , on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    