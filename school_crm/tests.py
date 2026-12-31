from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from .models import TrialBooking, TrialSlot


class TrialBookingTests(TestCase):
    def setUp(self):
        self.slot = TrialSlot.objects.create(starts_at=timezone.now() + timedelta(days=2), published=True)
        self.booking_url = reverse('book-trial')
        self.data = {'slot': self.slot.pk, 'guardian_email': 'family@example.test'}

    def test_public_page_lists_only_future_published_unbooked_slots(self):
        past = TrialSlot.objects.create(starts_at=timezone.now() - timedelta(days=2), published=True)
        draft = TrialSlot.objects.create(starts_at=timezone.now() + timedelta(days=3))
        page = self.client.get(self.booking_url)
        self.assertContains(page, 'Book a trial')
        self.assertContains(page, f'value="{self.slot.pk}"')
        self.assertNotContains(page, f'value="{past.pk}"')
        self.assertNotContains(page, f'value="{draft.pk}"')

    def test_anonymous_guardian_can_book_once_without_an_account(self):
        first = self.client.post(self.booking_url, self.data, follow=True)
        self.assertContains(first, 'Your trial is booked.')
        booking = TrialBooking.objects.get()
        self.assertEqual(booking.guardian_email, 'family@example.test')
        self.assertEqual(booking.status, TrialBooking.Status.BOOKED)
        self.assertEqual(get_user_model().objects.count(), 0)
        self.assertNotContains(first, booking.guardian_email)
        second = self.client.post(self.booking_url, self.data)
        self.assertContains(second, 'That time is no longer available.', status_code=409)
        self.assertEqual(TrialBooking.objects.count(), 1)

    def test_invalid_email_is_rejected_without_creating_a_booking(self):
        response = self.client.post(self.booking_url, {**self.data, 'guardian_email': 'bad address'})
        self.assertContains(response, 'Enter a valid email address.', status_code=400)
        self.assertFalse(TrialBooking.objects.exists())

    def test_csrf_is_enforced_and_booking_is_admin_only(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post(self.booking_url, self.data).status_code, 403)
        booking = TrialBooking.objects.create(slot=self.slot, guardian_email='family@example.test')
        admin_url = reverse('admin:school_crm_trialbooking_change', args=[booking.pk])
        self.assertRedirects(self.client.get(admin_url), f'/admin/login/?next={admin_url}')
        ordinary_user = get_user_model().objects.create_user('ordinary')
        self.client.force_login(ordinary_user)
        self.assertRedirects(self.client.get(admin_url), f'/admin/login/?next={admin_url}')
        owner = get_user_model().objects.create_superuser('owner')
        self.client.force_login(owner)
        self.assertContains(self.client.get(admin_url), booking.guardian_email)
        premature = self.client.post(admin_url, {'status': 'completed', '_save': 'Save'})
        self.assertContains(premature, 'A trial cannot be completed before its start time.')
        booking.refresh_from_db()
        self.assertEqual(booking.status, TrialBooking.Status.BOOKED)
        TrialSlot.objects.filter(pk=self.slot.pk).update(starts_at=timezone.now() - timedelta(hours=1))
        self.client.post(admin_url, {'status': 'completed', '_save': 'Save'})
        booking.refresh_from_db()
        self.assertEqual(booking.status, TrialBooking.Status.COMPLETED)
