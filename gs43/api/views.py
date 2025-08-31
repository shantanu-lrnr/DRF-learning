from django.shortcuts import render
from .serializers import SingerSerializer,SongSerializer
from rest_framework.viewsets import ModelViewSet
from .models import Singer,Song

# Create your views here.


class SingerViewSet(ModelViewSet):
    queryset = Singer.objects.all()
    serializer_class = SingerSerializer

class SongViewSet(ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer