from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username = models.CharField(max_length=30, null=True, blank=True)
    Password = models.CharField(max_length=30, null=True, blank=True)
    Usertype = models.CharField(max_length=30, null=True, blank=True)
    
class UserTable(models.Model):
    LOGIN = models.ForeignKey(LoginTable, on_delete=models.CASCADE)
    Name = models.CharField(max_length=30, null=True, blank=True)
    Email = models.CharField(max_length=30, null=True, blank=True)
    PhoneNo = models.BigIntegerField(null=True, blank=True)
    DOB = models.DateField(null=True, blank=True)
    Age = models.IntegerField(null=True, blank=True)
    Gender = models.CharField(max_length=10,null=True,blank=True)
    Address = models.CharField(max_length=100, null=True, blank=True)
    
class ComplaintTable(models.Model):
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE)
    Date = models.DateField(auto_now_add=True)
    Complaint = models.CharField(max_length=500, null=True, blank=True)
    Reply=models.CharField(max_length=500,null=True,blank=True)
    
    
class FeedbackTable(models.Model):
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE)
    Date = models.DateField(auto_now_add=True)
    Feedback = models.CharField(max_length=500, null=True, blank=True)
    