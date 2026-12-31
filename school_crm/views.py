from django import forms
from django.db import transaction
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_safe

from .models import TrialBooking, TrialSlot


class BookingForm(forms.Form):
    slot = forms.IntegerField(min_value=1, max_value=2**63 - 1)
    guardian_email = forms.EmailField(max_length=254, label='Parent or guardian email',
        widget=forms.EmailInput(attrs={'autocomplete': 'email'}))


def available_slots():
    return TrialSlot.objects.filter(published=True, starts_at__gt=timezone.now(), booking__isnull=True)


@never_cache
@require_http_methods(['GET', 'POST'])
def book_trial(request):
    form = BookingForm(request.POST if request.method == 'POST' else None)
    status = 200
    if request.method == 'POST':
        if form.is_valid():
            # BEGIN IMMEDIATE serializes the availability check with SQLite writers;
            # the database also enforces one reservation per slot.
            with transaction.atomic():
                slot = available_slots().filter(pk=form.cleaned_data['slot']).first()
                if slot is not None:
                    TrialBooking.objects.create(slot=slot, guardian_email=form.cleaned_data['guardian_email'])
            if slot is not None:
                request.session['trial_booked'] = True
                return redirect('trial-booked')
            form.add_error('slot', 'That time is no longer available. Choose another time.')
            status = 409
        else:
            status = 400
    return render(request, 'school_crm/trial.html', {'form': form, 'slots': list(available_slots())}, status=status)


@never_cache
@require_safe
def booked(request):
    if not request.session.get('trial_booked'):
        return redirect('book-trial')
    return render(request, 'school_crm/booked.html')
