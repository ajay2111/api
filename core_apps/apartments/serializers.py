from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Apartment

User = get_user_model()

class ApartmentsSerializer(serializers.ModelSerializer):
    tenant = serializers.HiddenField(default= serializers.CurrentUserDefault())


    class Meta:
        model = Apartment
        fields = ["pkid", "updated_at"]