from typing import List
from django.contib.auth import get_user_model 
from django.db.models import QuerySet
from django.http import Http404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.views import APIView
from core_apps.common.renderers import GenericJSONRenderer
from .models import Profile
from .serializers import *
from .tasks import upload_avtar_to_cloudinary

User = get_user_model()

class StandardResultPagination(PageNumberPagination):
    page_sixe = 9 
    page_size_query_param = "page_size"
    max_page_size = 100

class profileListAPIView(generics.ListAPIView):
    serializer_class = ProfileSerializer
    renderer_classes = GenericJSONRenderer
    pagination_class = StandardResultPagination
    object_label = "profiles"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ["user__username","user__first_name", "user__last_name"]
    filterset_fields = ["occupation", "gender", "country_of_prigin"]


    def get_queryset(self):
        return (
            Profile.objects.exclude(user__is_staff=True).exclude(user__is_superuser=True).filter(occupation=Profile.Occupation.TENANT)
        )
    
class ProfileDetailAPIView(generics.RetrieveAPIView):
    serializer_class = ProfileSerializer

    def get_queryset(self):
        return Profile.objects.select_related("user").all()
    
    def get_object(self):
        try:
            return Profile.objects.get(user=self.request.user)
        except Profile.DoesNotExist:
            raise Http404("profile not found")

class ProfileUpdateAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    renderer_classes = GenericJSONRenderer
    object_label = "profile"

    def get_queryset(self):
        return Profile.objects.none()

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile 

    def perform_update(self, serializer):
        user_data = serializer.validated_data.pop("user", {})
        profile = serializer.save()
        User.objects.filter(id= self.request.user.id).update(**user_data)

        return profile
     

class AvatarUploadView(APIView):
    def patch(self, request,  *args, **kwargs):
        return self.upload_avatar(request, *args, **kwargs)
    

    def upload_avatar(self, request, *args, **kwargs):
        profile = request.user.profile
        serializer = AvatarUploadSerializer(profile, data=request.data)

        if serializer.is_valid():
            image = serializer.validated_data["avatar"]

            image_content = image.read()

            upload_avtar_to_cloudinary.delay(str(profile.id), image_content)

            return Response(
                {"message":"avatar uploaded"}, status.HTTP_202_ACCEPTED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class NonTenantProfileSerializer(generics.ListAPIView):
    serializer_class = ProfileSerializer
    renderer_classes = GenericJSONRenderer
    pagination_class = StandardResultPagination
    object_label = "no profiles tenant"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ["user__username","user__first_name", "user__last_name"]
    filterset_fields = ["occupation", "gender", "country_of_prigin"]


    def get_queryset(self):
        return (
            Profile.objects.exclude(user__is_staff=True).exclude(user__is_superuser=True).exclude(occupation=Profile.Occupation.TENANT)
        )