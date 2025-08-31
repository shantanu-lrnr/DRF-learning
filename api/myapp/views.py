from django.shortcuts import render
from rest_framework.response import Response
from .models import Student
from rest_framework.views import APIView
from rest_framework import status
from .serializers import StudentSerializer

# Create your views here.


class StudentAPI(APIView):
    def get(self,request,format=None,id=None):
        if id:
            try:
                data = Student.objects.get(pk=id)
                serializer = StudentSerializer(data)
                return Response(serializer.data,status=status.HTTP_200_OK)
            except Student.DoesNotExist:
                return Response({"error":"Student matching query doesn't exist"},status=status.HTTP_400_BAD_REQUEST)

        data = Student.objects.all()
        serializer = StudentSerializer(data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request,format=None):
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":"data inserted successfully","data":serializer.data},status=status.HTTP_201_CREATED)
        return Response({"error":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
    def put(self,request,format=None,id=None):
        data = request.data
        stu = Student.objects.get(pk=id)
        serializer = StudentSerializer(stu,data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":"data updated successfully","data":serializer.data},status=status.HTTP_201_CREATED)
        return Response({"error":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self,request,id=None,format=None):
        data = request.data
        stu = Student.objects.get(pk=id)
        serializer = StudentSerializer(stu,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":"data partial updated successfully","data":serializer.data},status=status.HTTP_201_CREATED)
        return Response({"error":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,id):
        try:
            stu = Student.objects.get(pk=id)
            stu.delete()
            return Response({"msg":"data deleted successfully"},status=status.HTTP_200_OK)
        except Student.DoesNotExist:
            return Response({"error":"Student matching query doesn't exist"},status=status.HTTP_400_BAD_REQUEST)

