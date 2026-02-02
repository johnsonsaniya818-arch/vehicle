from rest_framework import serializers
from vehicle.models import Vehicle
from django.contrib.auth.models import User

class SgnUpSerilizer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","password","email"]

        read_only_fields=["id"]

class VehicleSerializer(serializers.ModelSerializer):

    class Meta:

        model= Vehicle

        fields="__all__"

        read_only_fields=["id","owner"]



    