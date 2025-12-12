from django.urls import path
from . import views

urlpatterns = [
    path("staff/", views.staff, name="staff"),
    path("clients/", views.clients, name="clients"),
    path("services/", views.services, name="services"),
    path("appointment/", views.appointment, name="appointment"),
    path("post/", views.post, name="post"),
    path("purchased_services/", views.purchased_services, name="purchased_services"),
    path("work_schedule/", views.work_schedule, name="work_schedule")
]  
