from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _ 
from core_apps.common.models import TimeStampedModel


User = get_user_model()

class Apartment(TimeStampedModel):
    unit_number = models.CharField(
        verbose_name=_("unit number"),
        max_length=60,
        blank=True,
        null=True
    )
    building = models.CharField(
        verbose_name=_("building"),
        max_length=60
    )
    floor = models.PositiveIntegerField(
        verbose_name=_("floor")
    )
    tenant = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,  # required with SET_NULL
        blank=True,
        related_name="apartments",
        verbose_name=_("tenant")
    )

    def __str__(self):
        return f"unit:{self.unit_number} - building : {self.building} - floor: {self.floor}"