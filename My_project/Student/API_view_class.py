from .serializer import Student_Serializer ,Image_Serializer ,Custom_data
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .per import CustomPermisions
from rest_framework.permissions import AllowAny , IsAuthenticated
from .models import Student,Class_Name 

class API_Student_CB(APIView):
    permission_classes = [CustomPermisions]
    def get(self,request):
        query = Student.objects.all()
        json_data = Student_Serializer(query,many=True)
        return Response(json_data.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer = Student_Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    def put(self,request,id):
        try:
            student = Student.objects.get(id=id)
        except :
            return Response({'message':'Student Not Found'},status=status.HTTP_404_NOT_FOUND)
        serializer = Student_Serializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Update success full'},status=status.HTTP_200_OK)
        
    def patch(self,request,id):
        try:
            student = Student.objects.get(id=id)
        except :
            return Response({'message':'Student Not Found'},status=status.HTTP_404_NOT_FOUND)
        serializer = Student_Serializer(student,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Update success full'},status=status.HTTP_200_OK)
        
    def delete(self,request,id):
        try:
            student = Student.objects.get(id=id)
        except :
            return Response({'message':'Student Not Found'},status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response({'message':'Delete success full'},status=status.HTTP_200_OK)

class Image_API(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        serializer = Image_Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Upload Success full'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_406_NOT_ACCEPTABLE)
    
class custom_api(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        serializer = Custom_data(data=request.data)
        if serializer.is_valid():
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_500_INTERNAL_SERVER_ERROR)
