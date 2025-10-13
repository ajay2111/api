from django.db import models
from autoslug import AutoSluField
from cloudinary.models import CloudinaryField
from django.contrib.auth import get_user_model
from django.db import models
from django.utils.translation import gettext_lazy as _ 
from django_countries.fields import CountryField
from phonenumber_field.modelsfields import PhoneNumberField 

from core_apps.common.models import TimeStampedModel


User = get_user_model()

def get_user_username(instance:"Profile"):
    return instance.user.username

class Profile(TimeStampedModel):
    class Gender(models.TextChoices):
        MALE = "Male", _("Male")
        FEMALE = "Female", _("Female")
        OTHER = "Other", _("Other")

    class Occupation(models.TextChoices):
        MASON = "Mason", _("Mason")
        CARPENTER = "Carpenter", _("Carpenter")
        PLUMBER = "Plumber", _("Plumber")
        ROOFER = "Roofer", _("Roofer")
        PAINTER = "Painter", _("Painter")
        ELECTRICIAN = "Electrician", _("Electrician")
        HVAC = "HVAC", _("HVAC")
        TENANT = "Tenant", _("Tenant")

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = CloudinaryField(verbose_name=_("Avatar"), blank=True, null=True)
    gender = models.CharField(
        verbose_name=_("Gender"),
        max_length=60,
        choices=Gender.choices,
        default=Gender.OTHER,
    )
    occupation = models.CharField(
        verbose_name=_("Occupation"),
        max_length=60,
        choices=Occupation.choices,
        default=Occupation.TENANT,
    )
    bio = models.TextField(verbose_name=_("Bio"), blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    country_of_origin = models.CharField(max_length=100, blank=True, null=True)
    city_of_origin = models.CharField(max_length=100, blank=True, null=True)
    report_count = models.PositiveIntegerField(default=0)
    reputation = models.PositiveIntegerField(default=100)
    slug = AutoSlugField(populate_from="user__username", unique=True)

    @property
    def is_banned(self):
        return self.report_count >= 5
    
    def update_reputation(self):
        self.reputation = max(0,100 - self.report_count * 20)

    def save(self, *args, **kwargs):
        self.update_reputation()
        super.save(*args, **kwargs)



