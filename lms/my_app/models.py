from django.db import models

# Create your models here.

class user_master(models.Model):
    name=models.CharField(max_length=30)
    email=models.CharField(max_length=50)
    mobile=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    role_name=models.CharField(max_length=30)
    status=models.CharField(max_length=30,default="inactive")
    branch = models.ForeignKey('branch', on_delete=models.SET_NULL, null=True, blank=True)
    semester = models.ForeignKey('semester', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name 


class branch(models.Model):
    branchName = models.CharField(max_length=50)

    def __str__(self):
        return self.branchName
    
class semester(models.Model):
    semesterName = models.CharField(max_length=50)

    def __str__(self):
        return self.semesterName
    
class video(models.Model):
    title = models.CharField(max_length=100)
    video_file = models.FileField(upload_to='videos/')
    branch = models.ForeignKey(branch, on_delete=models.CASCADE)
    semester = models.ForeignKey(semester, on_delete=models.CASCADE)
    uploaded_by = models.ForeignKey(user_master, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

