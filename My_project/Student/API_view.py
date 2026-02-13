from .serializer import Student_Serializer
from rest_framework.decorators import api_view ,permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Student,Class_Name
from rest_framework.permissions import IsAuthenticated

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def API_Student(request):
    if request.method == "GET":
        query = Student.objects.all()
        json_data = Student_Serializer(query,many=True)
        return Response(json_data.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = Student_Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response({'message':'Invalid request'})

@api_view(['GET','PUT','PATCH',"DELETE"])
def API_student_id(request,id):
    try:
        student = Student.objects.get(id=id)
    except :
        return Response({'message':'Student Not Found'},status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = Student_Serializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = Student_Serializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Update success full'},status=status.HTTP_200_OK)
    elif request.method == 'PATCH':
        serializer = Student_Serializer(student,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':'Update success full'},status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_304_NOT_MODIFIED)
    elif request.method == "DELETE":
        student.delete()
        return Response({'message':'Delete success full'},status=status.HTTP_200_OK)
    return Response(status=status.HTTP_400_BAD_REQUEST)