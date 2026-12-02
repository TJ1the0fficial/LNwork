from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from front.forms import *
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import UploadedFile, InMemoryUploadedFile

# Create your views here.
def fill_with_options():
    return [] # check database

def hub(request):
    files = {
        "options" : fill_with_options(),
        "form" : FileModelForm()
    }

    if (files["options"].__len__() == 0):
        files = { "options" : ["no files uploaded yet"]}

    return render(request, "front/hub.html", context=files)

def file_upload(request : HttpRequest):
    if request.method == "POST" and len(request.FILES) > 0:
        form = FileModelForm(request.POST, request.FILES)
        if form.is_valid():
            files = request.FILES.getlist("requested_file_test")

            for file in files:
                if isinstance(file,UploadedFile):
                    file_object = FileModel.objects.create()
                    
                    file_name = default_storage.save(f"uploaded/{file_object.pk}",file)

        else:
            raise ValueError(f"Form is not valid!\nform.errors : {form.errors}")
    elif len(request.FILES) == 0:
        print("0 files have been transfered in the form")
        form = FileModelForm()
    else:
        print(request.method)
        form = FileModelForm()

    # 3. we redirect the user to the hub
    return redirect("hub")

def file_download(request : HttpRequest):
    print(request.headers)

    return HttpResponse()