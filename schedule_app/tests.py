from django.test import TestCase
from django.core.exceptions import ValidationError
from datetime import date, time
from schedule_app.models import Schedule, Holiday
from schedule_app.api.serializer import ScheduleSerializerClass, HolidaySerializerClass

class ScheduleModelTest(TestCase):
    
    def setUp(self):

        self.schedule = Schedule.objects.create(
            customer_name="Max Mustermann",
            customer_email="max@example.com",
            customer_phone="0123456789",
            title="Haarschnitt",
            date=date(2026, 2, 10),
            start=time(10, 0),
            end=time(11, 0)
        )
    
    def test_schedule_creation(self):
        self.assertEqual(self.schedule.customer_name, "Max Mustermann")
        self.assertEqual(self.schedule.title, "Haarschnitt")
        self.assertIsNotNone(self.schedule.created_at)
        self.assertIsNotNone(self.schedule.updated_at)
    
    def test_schedule_str_representation(self):
        self.assertIsInstance(str(self.schedule), str)


class HolidayModelTest(TestCase):
    
    def test_holiday_creation(self):

        holiday = Holiday.objects.create(
            name="Weihnachten",
            start=date(2026, 12, 24),
            end=date(2026, 12, 26)
        )
        self.assertEqual(holiday.name, "Weihnachten")
        self.assertEqual(str(holiday), "Weihnachten | 2026")
    
    def test_holiday_validation_end_before_start(self):
        holiday = Holiday(
            name="Ungültiger Urlaub",
            start=date(2026, 12, 26),
            end=date(2026, 12, 24)
        )
        with self.assertRaises(ValidationError):
            holiday.clean()
    
    def test_holiday_ordering(self):
        Holiday.objects.create(name="Später", start=date(2026, 6, 1), end=date(2026, 6, 5))
        Holiday.objects.create(name="Früher", start=date(2026, 3, 1), end=date(2026, 3, 5))
    
        holidays = Holiday.objects.all()
        self.assertEqual(holidays[0].name, "Früher")
        self.assertEqual(holidays[1].name, "Später")


class ScheduleSerializerTest(TestCase):
    
    def setUp(self):
        self.valid_data = {
            'customer_name': 'Anna Schmidt',
            'customer_email': 'anna@example.com',
            'customer_phone': '0987654321',
            'title': 'Beratung',
            'date': date(2026, 2, 12),
            'start': time(14, 0),
            'end': time(15, 0),
            'comment': 'Test Kommentar'
        }
    
    def test_serializer_with_valid_data(self):
        serializer = ScheduleSerializerClass(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        schedule = serializer.save()
        self.assertEqual(schedule.customer_name, 'Anna Schmidt')
    
    def test_serializer_rejects_end_before_start(self):
        invalid_data = self.valid_data.copy()
        invalid_data['start'] = time(15, 0)
        invalid_data['end'] = time(14, 0)
        
        serializer = ScheduleSerializerClass(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('error', serializer.errors)
    
    def test_serializer_detects_overlap(self):
        Schedule.objects.create(
            customer_name='Person 1',
            customer_email='p1@example.com',
            customer_phone='111',
            title='Termin 1',
            date=date(2026, 2, 12),
            start=time(10, 0),
            end=time(11, 0)
        )
        
        overlapping_data = self.valid_data.copy()
        overlapping_data['date'] = date(2026, 2, 12)
        overlapping_data['start'] = time(10, 30)
        overlapping_data['end'] = time(11, 30)
        
        serializer = ScheduleSerializerClass(data=overlapping_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('error', serializer.errors)
    
    def test_serializer_allows_non_overlapping(self):
        Schedule.objects.create(
            customer_name='Person 1',
            customer_email='p1@example.com',
            customer_phone='111',
            title='Termin 1',
            date=date(2026, 2, 12),
            start=time(10, 0),
            end=time(11, 0)
        )
        

        non_overlapping_data = self.valid_data.copy()
        non_overlapping_data['date'] = date(2026, 2, 12)
        non_overlapping_data['start'] = time(11, 0)
        non_overlapping_data['end'] = time(12, 0)
        
        serializer = ScheduleSerializerClass(data=non_overlapping_data)
        self.assertTrue(serializer.is_valid())



class HolidaySerializerTest(TestCase):

    def test_serializer_with_valid_data(self):

        data = {
            'name': 'Sommerurlaub',
            'start': date(2026, 7, 1),
            'end': date(2026, 7, 15)
        }
        serializer = HolidaySerializerClass(data=data)
        self.assertTrue(serializer.is_valid())
        holiday = serializer.save()
        self.assertEqual(holiday.name, 'Sommerurlaub')