from django.db import models

# Create your models here.

class DirectoryModel(models.Model):
    name = models.TextField(max_length=255, null=True, blank=True, default="Unknown")
    parent_directory = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)

class FileModel(models.Model):
    name = models.TextField(max_length=255, null=True, blank=True, default="Unknown")
    parent_directory = models.ForeignKey(DirectoryModel, on_delete=models.CASCADE, null=True, blank=True)
    type = models.TextField(max_length=15, null=True, blank=True)