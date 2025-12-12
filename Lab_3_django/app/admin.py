from django.contrib import admin

from .models import *

admin.site.register(Client)
admin.site.register(Staff)
admin.site.register(Post)
admin.site.register(Work_Schedule)
admin.site.register(Service)
admin.site.register(Purchased_Service)
admin.site.register(Appointment)

# Register your models here.
