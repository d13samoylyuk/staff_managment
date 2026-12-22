from django.urls import path
from . import views


urlpatterns = [
    path("", views.main, name='main'),
    path("staff/", views.staff, name="staff"),
    path('staff/unit-info/<int:id>', views.unit_info, name='unit-info'),
]