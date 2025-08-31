from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from rest_framework import status

# Create your views here.


class StudentAPI(APIView):
    def get(self,request,format=None,id=None):
        if id is not None:
            try:
                student = Student.objects.get(pk=id)
                serializer = StudentSerializer(student)
                return Response(serializer.data)
            except Student.DoesNotExist:
                return Response({'msg': "Student matching query does not exist."},status=status.HTTP_400_BAD_REQUEST)
        else:
            students = Student.objects.all()
            serializer = StudentSerializer(students,many=True)
            return Response(serializer.data)
        
    def post(self,request,format=None):
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'data inserted successfully','data':serializer.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'error':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
        
    def put(self,request,id=None,format=None):
        data = request.data
        stu = Student.objects.get(pk=id)
        serializer = StudentSerializer(stu,data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'data updated successfully','data':serializer.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'error':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
        
    def patch(self,request,id=None,format=None):
        data = request.data
        stu = Student.objects.get(pk=id)
        serializer = StudentSerializer(stu,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'data updated successfully','data':serializer.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'error':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
            

    def delete(self,request,id=None,format=None):
        try:
            stu = Student.objects.get(pk=id)
            stu.delete()
            return Response({'msg':'data deleted successfully'},status=status.HTTP_200_OK)
        except Student.DoesNotExist:
            return Response({'msg': "Student matching query does not exist."},status=status.HTTP_400_BAD_REQUEST)



