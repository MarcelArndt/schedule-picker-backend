
from rest_framework import generics
from schedule_app.models import Schedule, Holiday
from schedule_app.service import ensure_holidays_data
from schedule_app.api.serializer import ScheduleSerializerClass, HolidaySerializerClass
from django.utils.timezone import now

class ScheduleListCreateView(generics.ListCreateAPIView):

    serializer_class = ScheduleSerializerClass
    def get_queryset(self):
        return Schedule.objects.filter(end__gte=now()).order_by("start")
    

class HolidayListView(generics.ListAPIView):
    serializer_class = HolidaySerializerClass

    def get_queryset(self):
        ensure_holidays_data()
        return Holiday.objects.all()