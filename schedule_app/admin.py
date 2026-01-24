from django.contrib import admin
from schedule_app.models import Schedule, Holiday

# Register your models here.
admin.site.register(Schedule)

@admin.register(Holiday)
class HolidayAdmin(admin.ModelAdmin):
    list_display = ['name', 'start', 'end']
    
    def save_model(self, request, obj, form, change):
        obj.clean()
        super().save_model(request, obj, form, change)