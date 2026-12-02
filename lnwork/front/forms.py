from django import forms
from front.models import *

class FileModelForm(forms.ModelForm):
    class Meta: # crashes
        model = FileModel
        # fields = ("name","parent_directory","type",)
        fields = ()