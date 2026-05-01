from django.contrib import admin
# importing custom models from models file
from .models import Student, Faculty, Department, UserDetails

# Register your models here.

#registering custom created models
# Employee , Dept , UserDetails
admin.site.register(Department)
admin.site.register(Student)
admin.site.register(Faculty)
admin.site.register(UserDetails)