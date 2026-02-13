from rest_framework.viewsets import ModelViewSet
from .serializer import Student_Serializer
from .models import Student
from rest_framework.permissions import IsAuthenticated

class API_Student_MVS(ModelViewSet):
    permission_classes  = [IsAuthenticated]
    queryset = Student.objects.all()
    serializer_class = Student_Serializer