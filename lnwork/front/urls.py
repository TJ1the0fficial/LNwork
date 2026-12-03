from django.urls import path
from front import views

urlpatterns = [
    path("", views.hub, name="hub"),
    path("file_upload", views.file_upload, name="file_upload"),
    path("file_download/<int:pk>", views.file_download, name="file_download"),
    path("file_delete/<int:pk>", views.file_delete, name="file_delete")
]
