from django.db import models


class User(models.Model):
    staff_unit = models.ForeignKey(
        'staff.StaffUnit',
        null=True,
        blank=True,
        on_delete=models.SET_NULL, 
        related_name='user'
    )
    