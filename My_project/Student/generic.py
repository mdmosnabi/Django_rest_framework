from rest_framework.generics import (ListAPIView , CreateAPIView ,ListCreateAPIView ,GenericAPIView
                                    ,RetrieveAPIView,UpdateAPIView,DestroyAPIView,RetrieveDestroyAPIView)
from .serializer import Student_Serializer
from rest_framework.mixins import ListModelMixin ,CreateModelMixin ,UpdateModelMixin
from .models import Student

class Get_student_data(RetrieveDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = Student_Serializer

class Mixins_student(GenericAPIView,ListModelMixin,CreateModelMixin,UpdateModelMixin):
    queryset = Student.objects.all()
    serializer_class = Student_Serializer

    def get(self,request,*arg,**karg):
        return self.list(request)
    
    def post(self,request,*arg,**karg):
        return self.create(request)
    
    def put(self,request,*arg,**karg):
        return self.update(request)