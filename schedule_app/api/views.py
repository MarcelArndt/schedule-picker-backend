
from rest_framework import generics
from schedule_app.models import Schedule, OfficialHoliday
from schedule_app.service import ensure_holidays_data
from schedule_app.api.serializer import ScheduleSerializerClass, OfficialHolidaySerializerClass
from django.utils.timezone import now

class ScheduleListCreateView(generics.ListCreateAPIView):

    serializer_class = ScheduleSerializerClass
    def get_queryset(self):
        return Schedule.objects.filter(end__gte=now()).order_by("start")
    

class OfficialHolidayListView(generics.ListAPIView):
    serializer_class = OfficialHolidaySerializerClass

    def get_queryset(self):
        ensure_holidays_data()
        return OfficialHoliday.objects.all()