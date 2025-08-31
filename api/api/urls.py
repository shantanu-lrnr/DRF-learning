from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studentapi/',views.StudentAPI.as_view(),name='studentapi'),
    path('studentapi/<int:id>/',views.StudentAPI.as_view(),name='studentapi'),
]
