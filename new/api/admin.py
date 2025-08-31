from django.contrib import admin
from api.models import Student



# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id','name','roll','city']
    # list_display = [field.name for field in Student._meta.get_fields()]


# @admin.site.register(Student,StudentAdmin)



