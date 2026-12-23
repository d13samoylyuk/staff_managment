from django.db import models


class StaffUnit(models.Model):
    '''
    Basic data of all people working in the company, aka "employees".\n
    When refering to "Staff Unit", it means a person working in the company.
    '''
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)
    company = models.CharField(max_length=255, null=True)
    onboarding = models.DateField(null=True)


class Department(models.Model):
    '''
    Departments names.\n
    Company has Departments, and each of them has Positions.\n
    Deleting a Department deletes a Position, and not vice versa.
    '''
    department_name = models.CharField(max_length=255, unique=True)


class Positions(models.Model):
    '''
    Positions names and to which department they are related to.\n
    Each Department has Positions.\n
    Deleting a Department deletes a Position, and not vice versa. 
    '''
    position_name = models.CharField(max_length=255, unique=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='position'
    )


class UnitPosition(models.Model):
    '''
    Defines what Position each Staff Unit has.\n
    Staff Unit might be assign to several Positions.
    '''
    staff_unit = models.ForeignKey(
        StaffUnit,
        on_delete=models.DO_NOTHING,
        related_name='unit_position'
    )
    position = models.ForeignKey(
        Positions,
        on_delete=models.SET_NULL,
        related_name='unit_position'
    )
    assigned_at = models.DateField(null=False)
    ended_at = models.DateField(null=True)