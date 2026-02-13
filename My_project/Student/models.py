from django.db import models

class Class_Name(models.Model):
    name = models.CharField(max_length=20)
    total_sit = models.IntegerField(default=0)
    subject = models.TextField(blank=True,null=True)

    def __str__(self):
        return f"Class name is : {self.name}"
    
class Student(models.Model):
    name = models.CharField(max_length=255)
    roll = models.IntegerField(default=0)
    email = models.EmailField(unique=False)
    class_ref = models.ForeignKey(Class_Name,null=True,on_delete=models.SET_NULL,related_name='students')

    def __str__(self):
        return f"Student name is : {self.name}"

class Image(models.Model):
    title = models.CharField(max_length=255)
    file = models.ImageField(upload_to='Images/',null=True,blank=True)

    def __str__(self):
        return f'Image of : {self.title}'
