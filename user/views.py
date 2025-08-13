from rest_framework import generics
from .models import UserBookingModel,UserRegisterModel
from .serializers import UserBookingModelSerializers,UserRegisterModelSerializers


class BookingListView(generics.ListAPIView):
    queryset = UserBookingModel.objects.all()
    serializer_class = UserBookingModelSerializers


class UserRegisterListView(generics.ListAPIView):
    queryset = UserRegisterModel.objects.all()
    serializer_class = UserRegisterModelSerializers


