from django.contrib import admin
from schedule_app.models import Schedule, OfficialHoliday

# Register your models here.
admin.site.register(Schedule)
admin.site.register(OfficialHoliday)