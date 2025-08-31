from django.shortcuts import render
from .serializers import StudentSerializer
from rest_framework.generics import ListAPIView
from .models import Student
from rest_framework.pagination import CursorPagination
from .mypagination import MyCursorPagination
# Create your views here.


class StudentList(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # pagination_class=CursorPagination
    pagination_class=MyCursorPagination





