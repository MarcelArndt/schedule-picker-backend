from rest_framework import serializers
from schedule_app.models import Schedule, Holiday

class ScheduleSerializerClass(serializers.ModelSerializer):

    class Meta():
        model = Schedule
        fields = ["date","title","start","end","comment","title","customer_phone","customer_email","customer_name"]

    def validate(self, data):
        date =  data.get("date")
        start = data.get("start")
        end = data.get("end")
        overlap_exists = Schedule.objects.filter(start__lt=end, end__gt=start).exists()
        if end <= start:
            raise serializers.ValidationError({'error':"Endzeit muss nach der Startzeit liegen."})
        if overlap_exists:
            raise serializers.ValidationError({'error':"Termin überschneidet sich mit einem bestehenden Termin."})
        return data
    
    def update(self, instance, validated_data):
        date =  validated_data.get("date")
        start = validated_data.get("start")
        end = validated_data.get("end")
        overlap_exists = Schedule.objects.filter(start__lt=end,end__gt=start)
        if end <= start:
            raise serializers.ValidationError({'error':"Endzeit muss nach der Startzeit liegen."})
        if self.instance:
            overlap_exists = overlap_exists.exclude(pk=self.instance.pk)
        if overlap_exists.exists():
            raise serializers.ValidationError({'error':"Termin überschneidet sich mit einem bestehenden Termin."})
        return super().update(instance, validated_data)
    

class HolidaySerializerClass(serializers.ModelSerializer):
    class Meta():
        model = Holiday
        fields = ["name", "start", "end"]
