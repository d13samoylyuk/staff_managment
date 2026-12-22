from django.contrib import admin
from .models import StaffUnit


class Staff_Unit_admin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "company")
    pass


admin.site.register(StaffUnit, Staff_Unit_admin)