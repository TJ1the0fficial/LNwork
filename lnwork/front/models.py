from django.db import models

# Create your models here.
class DirectoryModel(models.Model):
    name = models.TextField(max_length=255, null=True, blank=True, default="Unknown")
    parent_directory = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)

class FileModel(models.Model):
    name = models.TextField(max_length=255, null=True, blank=True, default="Unknown")
    parent_directory = models.ForeignKey(DirectoryModel, on_delete=models.CASCADE, null=True, blank=True)
    type = models.TextField(max_length=15, null=True, blank=True)

class UserModel(models.Model):
    name = models.TextField(max_length=30, unique=True)
    email = models.TextField(max_length=254, unique=True) # max can only be maximum 254!
    password = models.TextField(max_length=100)

class OwnershipModel(models.Model):
    name = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    file = models.ForeignKey(FileModel, on_delete=models.CASCADE)