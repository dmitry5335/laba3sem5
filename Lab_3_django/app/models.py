from django.db import models

# Должность
class Post(models.Model):
    post_title = models.CharField(max_length=40)
    post_description = models.CharField(max_length=300)
    wage = models.IntegerField()
    def __str__(self):
        return self.post_title

# График работы
class Work_Schedule(models.Model):
    work_schedule_type = models.CharField(max_length=40)
    work_start_time = models.TimeField()
    work_finish_time = models.TimeField()
    def __str__(self):
        return self.work_schedule_type

# Сотрудники
class Staff(models.Model):
    last_name = models.CharField(max_length=40)
    first_name = models.CharField(max_length=40)
    patronymic = models.CharField(max_length=40)
    position = models.ForeignKey(Post, on_delete=models.CASCADE)
    passport_data = models.CharField(max_length=10)
    phone = models.CharField(max_length=16)
    work_time = models.ForeignKey(Work_Schedule, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
# Клиенты  
class Client(models.Model):
    last_name = models.CharField(max_length=40)
    first_name = models.CharField(max_length=40)
    patronymic = models.CharField(max_length=40)
    gender = models.CharField(max_length=15)
    birthday = models.DateField()
    passport_data = models.CharField(max_length=10)
    phone = models.CharField(max_length=16)
    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
# Прием
class Appointment(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    diagnosis = models.CharField(max_length=80)
    plan_treatment = models.CharField(max_length=300)
    date_visit = models.DateField()
    time_visit = models.TimeField()
    total_cost = models.IntegerField()
    def __str__(self):
        return f"Прием: {self.id} - {self.client}"

# Услуги
class Service(models.Model):
    service_name = models.CharField(max_length=40)
    service_description = models.CharField(max_length=300)
    price = models.IntegerField()
    def __str__(self):
        return self.service_name

# Приобретаемые услуги
class Purchased_Service(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    def __str__(self):
        return f"{self.service} - {self.appointment}"


# Create your models here.
