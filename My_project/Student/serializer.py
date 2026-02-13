from rest_framework.serializers import ModelSerializer
from .models import Student,Class_Name ,Image
from rest_framework import serializers

class Student_Serializer(ModelSerializer):
    class Meta:
        model = Student
        # fields = ['id','name'] for sepcific fields
        fields = '__all__'

class Image_Serializer(ModelSerializer):
    class Meta:
        model = Image
        fields = '__all__'

class Custom_data(serializers.Serializer):
    id = serializers.IntegerField(required=True)
    data = serializers.CharField(allow_blank=True)

    def validate_data(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                'data must be gater then 3 character'
            )
        return value
    def validate(self, value):
        if not (value["id"] and value["data"]):
            raise serializers.ValidationError(
                'id and data you have to given'
            )
        return value