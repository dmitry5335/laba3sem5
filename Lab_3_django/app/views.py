from django.shortcuts import render
from django.http import HttpResponse
from .models import *

# Сотрудники
def staff(request):
    staff = Staff.objects.select_related('position', 'work_time').all()
    return render(request, 'app/staff.html', {'staff': staff})


# Клиенты
def clients(request):
    clients = Client.objects.all().order_by('last_name', 'first_name')
    return render(request, 'app/clients.html', {'clients': clients})

# Услуги
def services(request):
    services = Service.objects.all().order_by('service_name')
    return render(request, 'app/services.html', {'services': services})

# Прием
def appointment(request):
    appointments = Appointment.objects.select_related('client', 'staff').all().order_by('date_visit', 'time_visit')
    return render(request, 'app/appointment.html', {'appointments': appointments})

# Должность
def post(request):
    posts = Post.objects.all()
    return render(request, 'app/post.html', {'posts': posts})

# Приобретаемые услуги
def purchased_services(request):
    purchased = Purchased_Service.objects.select_related('appointment', 'service').all()
    return render(request, 'app/purchased_services.html', {'purchased': purchased})

# График работы
def work_schedule(request):
    schedules = Work_Schedule.objects.all()
    return render(request, 'app/work_schedule.html', {'schedules': schedules})


# Create your views here.
