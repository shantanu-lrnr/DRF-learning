from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import StudentSerializer
from .models import Student
from rest_framework.response import Response


class StudentAPI(APIView):
    def get(self,request,*args, **kwargs):
        print(kwargs)
        id = kwargs.get("id")
        print(id)
        if id:
            try:
                data = Student.objects.get(pk=id)
                serializer = StudentSerializer(data)
                return Response(serializer.data)
            except :
                return Response({"error":"Student matching query does not exist."})
        else:
            data = Student.objects.all()
            print(data)
            serializer = StudentSerializer(data,many=True)
            print(serializer.data)
            return Response(serializer.data)

# class SingleStudent(APIView):
#     def get(self,request,*args, **kwargs):
#         try:
#             id = kwargs.get("id")
#             data = Student.objects.get(pk=id)
#             serializer = StudentSerializer(data)
#             return Response(serializer.data)
#         # except Exception as e:
#         except Student.DoesNotExist:
#             return Response({"error":"Student matching query does not exist."})












