from django.db import models


class Schedule(models.Model):
    customer_name = models.CharField(max_length=30, blank=False)
    customer_email = models.CharField(max_length=30, blank=False)
    customer_phone = models.CharField(max_length=30, blank=False)
    title = models.CharField(max_length=30)
    comment = models.TextField(blank=True)
    date = models.DateField(blank=False, null=False)
    start = models.TimeField()
    end = models.TimeField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["start", "end"]),
        ]

class OfficialHoliday (models.Model):
    date = models.DateField(blank=False, null=False)
    name = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"{self.name} | {self.date.year}"
    
    class Meta:
        ordering = ["date"]