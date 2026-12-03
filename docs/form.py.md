---
tags:
  - file-explanation
aliases:
  - forms
---
Forms are the way to get data from the client
``` Python
from django import forms
from front.models import *

class FileModelForm(forms.ModelForm):
    class Meta: # crashes
        model = FileModel
        # If I wanted to include fillable fields to fill in the browser
        # fields = ("name","parent_directory","type",)
        fields = ()
```

Can be applied in the html file as `{{ form }}` with before it `{% csrf_token %}`