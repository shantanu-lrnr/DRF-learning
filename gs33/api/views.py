from django.shortcuts import render
from django.http import JsonResponse
import io
from rest_framework.parsers import JSONParser
from .serializers import StudentSerializer
from .models import Student
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from django.utils.decorators import method_decorator

# Create your views here.

# @csrf_exempt
# def student_api(request):
#     if request.method == 'GET':
#         json_data = request.body
#         stream  = io.BytesIO(json_data)
#         pythondata = JSONParser().parse(stream)
#         id = pythondata.get('id')
#         if id:
#             stu = Student.objects.get(pk=id)
#             serializer = StudentSerializer(stu)
#             return JsonResponse(serializer.data)
#         stu = Student.objects.all()
#         serializer = StudentSerializer(stu,many=True)
#         return JsonResponse(serializer.data,safe=False)
    
#     if request.method == 'POST':
#         json_data = request.body
#         stream  = io.BytesIO(json_data)
#         pythondata = JSONParser().parse(stream)
#         serializer = StudentSerializer(data=pythondata)
#         if serializer.is_valid():
#             serializer.save()
#             res = {'msg':'Data created successfully'}
#             return JsonResponse(res)
#         return JsonResponse(serializer.errors)
    
#     if request.method == 'PUT':
#         json_data = request.body
#         stream  = io.BytesIO(json_data)
#         pythondata = JSONParser().parse(stream)
#         id = pythondata.get('id')
#         stu = Student.objects.get(pk=id)
#         serializer = StudentSerializer(stu,data=pythondata)
#         if serializer.is_valid():
#             serializer.save()
#             res = {'msg':'Data update successfully'}
#             return JsonResponse(res)
#         return JsonResponse(serializer.errors)
    
#     if request.method == 'DELETE':
#         json_data = request.body
#         stream  = io.BytesIO(json_data)
#         pythondata = JSONParser().parse(stream)
#         id = pythondata.get('id')
#         if id:
#             stu = Student.objects.get(pk=id)
#             stu.delete()
#             res = {'msg':'Data deleted successfully'}
#             return JsonResponse(res)
        
@method_decorator(csrf_exempt,name='dispatch')
class StudentAPI(View):
    def get(self,request):
        json_data = request.body
        stream  = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')
        if id:
            stu = Student.objects.get(pk=id)
            serializer = StudentSerializer(stu)
            return JsonResponse(serializer.data)
        stu = Student.objects.all()
        serializer = StudentSerializer(stu,many=True)
        return JsonResponse(serializer.data,safe=False)
    
    def post(self,request):
        json_data = request.body
        stream  = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        serializer = StudentSerializer(data=pythondata)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'Data created successfully'}
            return JsonResponse(res)
        return JsonResponse(serializer.errors)
    
    def put(self,request):
        json_data = request.body
        stream  = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')
        stu = Student.objects.get(pk=id)
        serializer = StudentSerializer(stu,data=pythondata)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'Data update successfully'}
            return JsonResponse(res)
        return JsonResponse(serializer.errors)
    
    def delete(self,request):
        json_data = request.body
        stream  = io.BytesIO(json_data)
        pythondata = JSONParser().parse(stream)
        id = pythondata.get('id')
        if id:
            stu = Student.objects.get(pk=id)
            stu.delete()
            res = {'msg':'Data deleted successfully'}
            return JsonResponse(res)



        


        
        

        
            


