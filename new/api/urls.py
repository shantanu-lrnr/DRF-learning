from django.urls import path
from api import views


urlpatterns = [

    path('api/',views.StudentAPI.as_view(),name="details"),
    
    path('api/<int:id>/',views.StudentAPI.as_view(),name="single_student"),
]
