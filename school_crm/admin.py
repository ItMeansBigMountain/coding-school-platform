from django.contrib import admin

from .models import TrialBooking, TrialSlot


@admin.register(TrialSlot)
class TrialSlotAdmin(admin.ModelAdmin):
    list_display = ('starts_at', 'published')
    list_filter = ('published',)

    def get_readonly_fields(self, request, obj=None):
        return ('starts_at',) if obj and TrialBooking.objects.filter(slot=obj).exists() else ()


@admin.register(TrialBooking)
class TrialBookingAdmin(admin.ModelAdmin):
    list_display = ('slot', 'status', 'booked_at')
    list_filter = ('status',)
    readonly_fields = ('slot', 'guardian_email', 'booked_at')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
