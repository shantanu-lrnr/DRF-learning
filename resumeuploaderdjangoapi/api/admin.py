from django.contrib import admin
from .models import Profile

# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    # list_display=['id','name','email','dob','state','gender','location','pimage','rdoc']
    
    list_display = [field.name for field in Profile._meta.get_fields()]