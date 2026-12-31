from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class TrialSlot(models.Model):
    starts_at = models.DateTimeField(unique=True)
    published = models.BooleanField(default=False)

    class Meta:
        ordering = ['starts_at']

    def __str__(self):
        return self.starts_at.strftime('%a, %d %b %Y at %H:%M UTC')


class TrialBooking(models.Model):
    class Status(models.TextChoices):
        BOOKED = 'booked', 'Booked'
        COMPLETED = 'completed', 'Completed'

    slot = models.OneToOneField(TrialSlot, on_delete=models.PROTECT, related_name='booking')
    guardian_email = models.EmailField()
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.BOOKED)
    booked_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.status == self.Status.COMPLETED and self.slot_id and self.slot.starts_at > timezone.now():
            raise ValidationError({'status': 'A trial cannot be completed before its start time.'})
