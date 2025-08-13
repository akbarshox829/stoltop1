from django.contrib import admin
from django.utils.html import format_html
from .models import UserBookingModel, UserRegisterModel


@admin.register(UserBookingModel,)
class UserBookingAdmin(admin.ModelAdmin):
    list_display = ('restaurant_name', 'seat', 'phone_number', 'colored_status', 'time')
    list_filter = ('status', 'seat')
    search_fields = ('restaurant_name', 'phone_number')  

    def colored_status(self, obj):
        colors = {
            'pending': 'orange',
            'confirmed': 'green',
            'cancelled': 'red'
        }
        return format_html(
            '<span style="color: white; background-color: {}; padding: 4px 8px; border-radius: 5px;">{}</span>',
            colors.get(obj.status, 'gray'),
            obj.get_status_display()
        )
    colored_status.short_description = 'Status'


@admin.register(UserRegisterModel)
class UserRegisterModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'surname', 'age', 'email', 'phone_number', 'masked_password']

    def masked_password(self, obj):
        return '••••••'
    masked_password.short_description = 'Password'





   




