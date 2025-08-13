from django.urls import path
from .views import BookingListView,UserRegisterListView

urlpatterns = [
    path('userbookinglist/',BookingListView.as_view()),
    path('registerlist/',UserRegisterListView.as_view()),
]   


