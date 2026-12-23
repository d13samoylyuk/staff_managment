from django.db import models


class Shift(models.Model):
    shift_name = models.CharField(max_length=255, unique=True)


class ShiftLeader(models.Model):
    staff_unit = models.ForeignKey(
        'staff.StaffUnit', 
        on_delete=models.PROTECT, 
        related_name='shift_leader'
    )
    shift = models.ForeignKey(
        Shift, 
        on_delete=models.PROTECT, 
        related_name='shift_leader'
    )
    assigned_at = models.DateField(null=False)
    ended_at = models.DateField(null=True)


class UnitShift(models.Model):
    staff_unit = models.ForeignKey(
        'staff.StaffUnit', 
        on_delete=models.CASCADE, 
        related_name='unit_shift'
    )
    shift = models.ForeignKey(
        Shift, 
        on_delete=models.CASCADE, 
        related_name='unit_shift'
    )
    assigned_at = models.DateField(null=False)
    ended_at = models.DateField(null=True)


class Absence(models.Model):
    absence_reason = models.CharField(max_length=255)


class Attendance(models.Model):
    staff_unit = models.ForeignKey(
        'staff.StaffUnit', 
        on_delete=models.DO_NOTHING, 
        related_name='unit_attendance'
    )
    shift = models.ForeignKey(
        Shift, 
        on_delete=models.CASCADE, 
        related_name='unit_attendance'
    )
    date = models.DateField(null=False)
    is_present = models.BooleanField()
    absence_reason = models.ForeignKey(
        Absence,
        on_delete=models.PROTECT,
        related_name='unit_attendance'
    )
    logged_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        related_name='unit_attendance'
    )
    logged_at = models.DateTimeField(auto_now_add=True,
                                     editable=False)
    is_extra = models.BooleanField()


class ReportType(models.Model):
    report_type = models.CharField(max_length=255, unique=True)


class Report(models.Model):
    class Status(models.TextChoices):
        OPEN = 'open', 'Open'
        IN_PROGRESS = 'in_progress', 'In progress'
        RESOLVED = 'resolved', 'Resolved'

    report_type = models.ForeignKey(
        ReportType,
        on_delete=models.PROTECT,
        related_name='report'
    )
    report_text = models.CharField(max_length=1000, unique=True)
    logged_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        related_name='unit_attendance'
    )
    logged_at = models.DateTimeField(auto_now_add=True,
                                     editable=False)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN
    )
    shift = models.ForeignKey(
        Shift,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    department = models.ForeignKey(
        'staff.Department',
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )