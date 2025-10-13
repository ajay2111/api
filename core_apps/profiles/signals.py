import logging
from typing import type 
from django.db import models 
from django.db.models.signals import post_save
from django.dispatch import receiver


from config.settings.base import AUTH_USER_MODEL

from core_apps.profiles.models import Profile

logger = logging.getLogger(__name__)


@receiver(post_save, sender=AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Jab naya user create hota hai, automatic uska profile bhi banega
    """
    if created:
        Profile.objects.create(user=instance)
        
        logger.info(f"✅ Profile created for user: {instance.first_name} {instance.first_name}")
    else:
        logger.info(f"✅ Profile already exists for: {instance.first_name} {instance.first_name}")