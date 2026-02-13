from django.shortcuts import render 
from django.http import JsonResponse

from .models import Student,Class_Name

def home(req):
    return render(req,'form.html')

def student_json(request):
    obj = Student.objects.all().values()

    return JsonResponse({'data':list(obj)})