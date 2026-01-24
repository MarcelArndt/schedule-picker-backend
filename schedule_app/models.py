from django.db import models
from django.core.exceptions import ValidationError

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

class Holiday (models.Model):
    start = models.DateField(blank=False, null=True)
    end = models.DateField(blank=False, null=True)
    name = models.CharField(max_length=30, blank=True)

    def clean(self):
        if self.start and self.end and self.end < self.start:
            raise ValidationError({'end': 'Das Enddatum darf nicht vor dem Startdatum liegen.'})

    def __str__(self):
        return f"{self.name} | {self.start.year}"
    
    class Meta:
        ordering = ["start"]