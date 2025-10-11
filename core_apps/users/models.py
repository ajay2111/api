import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core import validators
from django.utils.translation import gettext_lazy as _
from core_apps.users.managers import UserManager


class UsernameValidator(validators.RegexValidator):
    regex = r'^[\w.@+-]+$'
    message = _(
        'Enter a valid username. This value may contain only letters, '
        'numbers, and @/./+/-/_ characters.'
    )
    flags = 0

class User(AbstractUser):
    pkid = models.BigAutoField(primary_key=True, editable=False)
    id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    first_name = models.CharField(verbose_name=_("first name"), max_length=60)
    last_name = models.CharField(verbose_name=_("last name"), max_length=60)
    email = models.EmailField(verbose_name=_("email address"), unique=True, db_index=True)
    username = models.CharField(verbose_name=
        _("username"),
        max_length=150,
        unique=True,            
        validators=[UsernameValidator]
    )

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]

    objects = UserManager()

    class Meta:
        verbose_name = _("user")
        verbose_name_plural = _("users")        
        ordering = ["-date_joined"]

    @property
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
