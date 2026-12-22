from django.db import models


class StaffUnit(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)
    company = models.CharField(max_length=255, null=True)
    onboarding = models.DateField(null=True)


#    def __str__(self):
#        return f"{self.first_name} {self.last_name}"


# class Positions(models.Model):