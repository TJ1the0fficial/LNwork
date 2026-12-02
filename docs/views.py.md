---
tags:
  - file-explanation
aliases:
  - views
---
I have just figured out, that views are the literally answer to the url of the site. The [[docs/urls.py.md|urls]] is the API! The client interacts with the server by making requests through the url, and then the server answers by giving a response!

``` Python
import re
from django.utils.timezone import datetime
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Hello, Django!")

def hello_there(request, name):
    print(request.build_absolute_uri()) #optional
    return render(
        request,
        'hello/hello_there.html',
        {
            'name': name,
            'date': datetime.now()
        }
    )
```