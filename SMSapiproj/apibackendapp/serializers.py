from rest_framework import serializers
from .models import Department, Student, Faculty, UserDetails
from django.contrib.auth.models import User

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta: #provide meta data to the model class
        model=Department #to use dept model
        fields='__all__' #to give back all the fields

class StudentSerializer(serializers.ModelSerializer):
    class Meta: #provide meta data to the model class
        model=Student #to use dept model
        fields='__all__' #to give back all the fields

class FacultySerializer(serializers.ModelSerializer):
    class Meta: #provide meta data to the model class
        model=Faculty #to use dept model
        fields='__all__' #to give back all the fields

class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta: #provide meta data to the model class
        model=UserDetails #to use dept model
        fields='__all__' #to give back all the fields

class UserSerializer(serializers.ModelSerializer):
    class Meta: #provide meta data to the model class
        model=User
        fields=('id','username') #to give back all the fields