from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "gender",
        "occupation",
        "slug",
    )
    list_display_links = ["id", "user"]
    list_filter = ["occupation"]
    search_fields = ("user__username", "user__email", "country_of_origin", "city_of_origin")
    readonly_fields = ("reputation", "slug", "created", "modified")
    ordering = ("-created",)
    fieldsets = (
        ("User Information", {
            "fields": ("user", "avatar", "bio")
        }),
        ("Personal Details", {
            "fields": ("gender", "occupation", "phone_number", "country_of_origin", "city_of_origin")
        }),
        ("System Info", {
            "fields": ("report_count", "reputation", "slug")
        }),
    )

    def is_banned_display(self, obj):
        return obj.is_banned
    is_banned_display.short_description = "Is Banned"
    is_banned_display.boolean = True  # ✅ Shows True/False icon in admin
