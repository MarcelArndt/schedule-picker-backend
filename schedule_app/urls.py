from django.urls import path
from schedule_app.api.views import ScheduleListCreateView, OfficialHolidayListView
urlpatterns = [
    path("schedules/", ScheduleListCreateView.as_view(), name='schedule_list'),
    path("schedules/holidays/", OfficialHolidayListView.as_view(), name='holidays_list'),
]