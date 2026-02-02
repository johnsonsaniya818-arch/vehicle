from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from vehicle.serilaizers import SgnUpSerilizer,VehicleSerializer
from vehicle.models import Vehicle
from django.contrib.auth.models import User

class SignupView(APIView):
        
    def post(self,request,*args,**kwargs):

        data=request.data

        serializer_instance=SgnUpSerilizer(data=data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(data=serializer_instance.data)
        

        else:

            return Response(data=serializer_instance.errors)
        
class VehicleCreateListView(APIView):

    authentication_classes=[authentication.BasicAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def post(self,request,*args,**kwargs):

        data=request.data

        serializer_instance=VehicleSerializer(data=data)

        if serializer_instance.is_valid():

            serializer_instance.save(owner=request.user)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)




