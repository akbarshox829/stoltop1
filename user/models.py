from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone



def validate_password(value:str):
    if len(value)<8:
        raise ValidationError('Pasword should be at least 8 character')
    else:
        for i in value:
            if i.isdigit():
                return
        raise ValidationError('Password should contain numbers')
    


class UserRegisterModel(models.Model):
    name = models.CharField(max_length=255, default='')
    surname = models.CharField(max_length=255, default='')
    age = models.IntegerField(default=0)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=64 , default='', validators=[validate_password,] )  
    phone_number = models.IntegerField(unique=True)


    class Meta:
        db_table = 'users'
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'
        
    def __str__(self):
        return self.name + '' +self.surname


class UserBookingModel(models.Model):

    SMALL = 'small'
    MEDIUM = 'medium'
    LARGE = 'large'



    SEAT_SIZE_CHOICES = [
        (SMALL, 'Kichik (1-4 kishilar  uchun moljallangan stol)'),
        (MEDIUM, 'O\'rtacha (1-6 kishilar  uchun moljallangan stol)'),
        (LARGE,  'Katta (1-10 kishilar  uchun moljallangan stol)'),
    ]



    PENDING = 'pending'
    CONFIRMED = 'confirmed'
    CANCELLED = 'cancelled'


    STATUS_CHOICES = [
    (PENDING, 'Kutilmoqda'),
    (CONFIRMED, 'Tasdiqlangan'),
    (CANCELLED, 'Bekor qilingan'),
    ]

  

    restaurant_name = models.CharField(max_length=300,default='')
    time = models.DateTimeField(default=timezone.now)
    seat = models.CharField(max_length=30, choices=SEAT_SIZE_CHOICES, default=SMALL)
    phone_number = models.CharField(max_length=20,  blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, db_default=PENDING)



    class Meta:
        db_table = 'userbooking'
        verbose_name = 'Buyurtma'
        verbose_name_plural = 'Buyurtmalar'

    def __str__(self):
        return f"{self.restaurant_name} - {self.get_seat_display()} - {self.get_status_display()}"
    



    



    












    



