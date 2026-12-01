from django.urls import path
from myapp.views import *
urlpatterns = [
    # path("", index, name="index"),
    # path("about", about, name="about"),
    # path("contact", contact, name="contact"),
    # path("help", help, name="help"),

    path("",index,name="index"),
    path("create",create,name="create"),
    path("display",display,name="display"),
    path("delete",delete_student,name="delete"),
    path("update",update_student,name="update")
]