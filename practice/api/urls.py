from django.urls import path
from api import views

urlpatterns = [
   path('studentapi/',views.StudentAPI.as_view()),
   path('studentapi/<int:id>/',views.StudentAPI.as_view()),
]