from django.contrib import admin
from .models import Apartment


@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ("unit_number", "building", "floor", "tenant", "created", "modified")
    list_filter = ("building", "floor")
    search_fields = ("unit_number", "building", "tenant__username", "tenant__email")
    ordering = ("building", "floor")
    readonly_fields = ("created", "modified")

    fieldsets = (
        (None, {
            "fields": ("unit_number", "building", "floor", "tenant")
        }),
        ("Timestamps", {
            "fields": ("created", "modified"),
            "classes": ("collapse",)
        }),
    )
