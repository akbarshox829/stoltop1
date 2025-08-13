from rest_framework.serializers import ModelSerializer, SerializerMetaclass
from .models import UserBookingModel,UserRegisterModel

class UserBookingModelSerializers(ModelSerializer):
    class Meta:
       model = UserBookingModel
       fields = ['restaurant_name','time','seat','phone_number','status']

class UserRegisterModelSerializers(ModelSerializer):
    class Meta:
       model = UserRegisterModel
       fields = ['name','surname','age','email','password','phone_number']




