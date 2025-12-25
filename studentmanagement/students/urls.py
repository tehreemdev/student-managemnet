from django.urls import path
from . import views

app_name = "students"

urlpatterns = [
    path("", views.student_list, name="list"),                     # /students/
    path("add/", views.student_create, name="add"),                # /students/add/
    path("<int:id>/edit/", views.student_update, name="edit"),     # /students/<id>/edit/
    path("<int:id>/delete/", views.student_delete, name="delete"), # /students/<id>/delete/
]
