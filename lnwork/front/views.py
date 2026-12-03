from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from front.forms import *
from django.core.files.storage import default_storage
from django.core.files import File
from django.core.files.uploadedfile import UploadedFile, InMemoryUploadedFile
from django.utils.encoding import smart_str
from django.utils.text import get_valid_filename

# Create your views here.
def fill_with_options():
    all_files = FileModel.objects.all()

    if not all_files.exists():
        return []

    all_option = []

    for file in all_files:
        all_option.append(file)

    return all_option

def hub(request):
    files = {
        "options" : fill_with_options(),
    }

    return render(request, "front/hub.html", context=files)

def file_upload(request : HttpRequest):
    # Step 1. check request method
    if request.method == "POST" and len(request.FILES) > 0:
        # Step 2. make a form to check if the data is valid
        form = FileModelForm(request.POST, request.FILES)
        if form.is_valid():
            # Step 3. get all of the files we uploaded into memory
            files = request.FILES.getlist("requested_file_test")

            """
            Step 4. Every file we have uploaded should go through a check if it is the correct type of instance.
            After this we will need to set the data which will get into the database.
            Then we save it to write it to disk.

            Files are separately saved and they are named as the private key (id) of the row their data got into.
            Now we have files in media/uploaded directory, which are named after their private key and without suffix.
            These files will be served to the user later on when requested.
            """
            for file in files:
                if isinstance(file,UploadedFile):
                    file_object = FileModel.objects.create()
                    split_file_name = file.name.split('.',maxsplit=1)
                    file_object.name = split_file_name[0]

                    # TODO: make a MIME type checker!
                    file_object.type = split_file_name[1]
                    file_object.save()
                    
                    file_name = default_storage.save(f"uploaded/{file_object.pk}",file)

        else:
            raise ValueError(f"Form is not valid!\nform.errors : {form.errors}")
    elif len(request.FILES) == 0:
        print("0 files have been transfered in the form")
        form = FileModelForm()
    else:
        print(request.method)
        form = FileModelForm()

    # x. we redirect the user to the hub
    return redirect("hub")

def file_download(request : HttpRequest, pk):
    file = default_storage.open("uploaded/"+str(pk),"rb")

    file_model = FileModel.objects.get(pk=pk)
    file_name = str(file_model.name) + "." + str(file_model.type) 

    response = HttpResponse(file, "text/plain")
    response['Content-Length']      = file.size    
    response['Content-Disposition'] = f'attachment; filename="{file_name}"'

    # return redirect("hub")
    return response

def file_delete(request : HttpRequest, pk):
    file : File
    record : FileModel

    # get file_model
    record = FileModel.objects.get(pk=pk)

    # does it exist? if not, alert the user of the bug!
    if record == record.DoesNotExist:
        return HttpResponse("The record from the database of the file is either missing or can not be deleted for now!")
        
    # if file doesn't exist, then it will definitely raise an error, which we will catch
    try:
        file = default_storage.open("uploaded/"+str(pk),"rb")
        file.close()
    except FileNotFoundError:
        return HttpResponse(f"File does not exist! id : {pk}")

    # success!
    record.delete()
    default_storage.delete("uploaded/"+str(pk))
    # return HttpResponse("Requested file does not exist. pk : "+str(pk))

    return redirect("hub")