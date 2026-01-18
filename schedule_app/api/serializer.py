from rest_framework import serializers
from schedule_app.models import Schedule, OfficialHoliday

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
    

class OfficialHolidaySerializerClass(serializers.ModelSerializer):
    class Meta():
        model = OfficialHoliday
        fields = ["date","name"]
    
    def validate(self, data):
        # Holiday_data_exists = prüft ob Holiday in der Datebase überhaupt vorhanden sind.
        # if not Holiday_data_exists:
        # ziehe dir neue Daten aus API für Holiday DE in NRW
        # neue funktion zum erstellen von neuen Einträge in de Datenbank für Holidays
        # prüfe ob daten für den Dezember in aktullen + nächstes jahr vorhanden sind.
        # falls nicht vorhanden neue Datenbank aus der API für Holiday DE in NRW erstellen.
        return data