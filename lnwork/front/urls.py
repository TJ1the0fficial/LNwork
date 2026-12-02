from django.urls import path
from front import views

urlpatterns = [
    path("", views.hub, name="hub"),
    path("test", views.file_upload, name="test")
]
