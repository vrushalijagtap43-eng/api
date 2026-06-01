from django.shortcuts import render
from rest_framework import serializers
from apiapp.serializer import StudentSerializer
from apiapp.models import Student
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
# Create your views here.


class StudentCurd(APIView):

    def get(self,request):
        student=Student.objects.all()
        serializer=StudentSerializer(student,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)

    def patch(self,request,id):

        try:
            student=Student.objects.get(id=id)
        except:
            return Response("not fount",status=status.HTTP_404_NOT_FOUND)
        serializer=StudentSerializer(student,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,id):
        try:
            student=Student.objects.get(id=id)
        except Student.DoesNotExist:
            return Response("not found",status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

