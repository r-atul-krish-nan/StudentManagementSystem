from django.shortcuts import render
#import all the required models and serializers
from .models import Student, Faculty, Department, UserDetails, User
from .serializers import StudentSerializer, DepartmentSerializer,FacultySerializer, UserDetailsSerializer, UserSerializer
from rest_framework import viewsets

# Create your views here.

#creating the dept view set by inheriting the model view set class
class DepartmentViewSet(viewsets.ModelViewSet):
    #define query set to query the objects we want to display
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

#creating the employee view set by inheriting the model view set class
class StudentViewSet(viewsets.ModelViewSet):
    #define query set to query the objects we want to display
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

#creating the employee view set by inheriting the model view set class
class FacultyViewSet(viewsets.ModelViewSet):
    #define query set to query the objects we want to display
    queryset = Faculty.objects.all()
    serializer_class = FacultySerializer

#creating the user details view set by inheriting the model view set class
class UserDetailsViewSet(viewsets.ModelViewSet):
    #define query set to query the objects we want to display
    queryset = UserDetails.objects.all()
    serializer_class = UserDetailsSerializer

#creating the user details view set by inheriting the model view set class
class UserViewSet(viewsets.ModelViewSet):
    #define query set to query the objects we want to display
    queryset = User.objects.all()
    serializer_class = UserSerializer