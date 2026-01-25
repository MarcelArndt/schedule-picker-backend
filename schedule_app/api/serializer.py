from rest_framework import serializers
from schedule_app.models import Schedule, Holiday
from schedule_app.service import is_date_in_holiday, is_date_in_weekend

class ScheduleSerializerClass(serializers.ModelSerializer):

    class Meta():
        model = Schedule
        fields = ["date","title","start","end","comment","title","customer_phone","customer_email","customer_name"]

    def validate(self, data):
        self._validate_overlap(data)
        self._validate_service(data)
        return data
    
    def update(self, instance, validated_data):
        self._validate_overlap(validated_data, instance)
        self._validate_service(validated_data)
        return super().update(instance, validated_data)


    def _validate_overlap(self, data, instance=None):
        start = data.get("start")
        end = data.get("end")
        date = data.get("date")
        qs = Schedule.objects.filter( date=date, start__lt=end, end__gt=start)

        if instance:
            qs = qs.exclude(pk=instance.pk)

        if qs.exists():
            raise serializers.ValidationError(
                {"error": "Termin überschneidet sich mit einem bestehenden Termin."}
            )


    def _validate_service(self, data):
        date = data.get("date")
        start = data.get("start")
        end = data.get("end")

        if end <= start:
            raise serializers.ValidationError({'error':"Endzeit muss nach der Startzeit liegen."})
        if is_date_in_holiday(date):
            raise serializers.ValidationError({'error':"Der gewählte Termin liegt in einem Urlaubs-/Feiertagszeitraum."})
        if is_date_in_weekend(date):
            raise serializers.ValidationError({'error':"Der gewählte Termin liegt im Wochenende"})


class HolidaySerializerClass(serializers.ModelSerializer):
    class Meta():
        model = Holiday
        fields = ["name", "start", "end"]
