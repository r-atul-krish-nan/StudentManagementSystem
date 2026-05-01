from django.db import models
#import sme libraries for user authen
from django.contrib.auth.models import User,Group

# Create your models here.
#create 1ST model dept
#create class dept inherit in model class
class Department(models.Model):
    DepartmentId = models.AutoField(primary_key=True)
    DepartmentName = models.CharField(max_length=250)
    
    #dept class is primted.it will primt the dept name
    #using a spcl fncd .\myvirtualenv\

    def __str__(self):
        return self.DepartmentName

class Student(models.Model):
    StudentId = models.AutoField(primary_key=True)
    StudentName = models.CharField(max_length=250)
    Age = models.IntegerField()
    Gender = models.CharField(max_length=250)
    Admission = models.DateField()
    Contact = models.CharField(max_length=250)

    DepartmentId = models.ForeignKey(Department,on_delete=models.CASCADE)
    IsActive = models.BooleanField(default=True)
    
    #dept class is primted.it will primt the dept name
    #using a spcl fn

    def __str__(self):
        return self.StudentName

class Faculty(models.Model):
    FacultyId = models.AutoField(primary_key=True)
    FacultyName = models.CharField(max_length=250)
    DateOfJoining = models.DateField()
    Contact = models.CharField(max_length=250)

    DepartmentId = models.ForeignKey(Department,on_delete=models.CASCADE)
    IsActive = models.BooleanField(default=True)
    
    #dept class is primted.it will primt the dept name
    #using a spcl fn

    def __str__(self):
        return self.FacultyName
    

#create user details model which is related to the default django user
class UserDetails(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,
                                related_name='User_details')
    #its an one to one field user
    #a related_name is given so that we can refer to this later in the code
    phoneno = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
        return self.user.username #return the username field of user obj