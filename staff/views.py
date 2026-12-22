from django.http import HttpResponse
from django.template import loader
from .models import StaffUnit


def main(request):
    template = loader.get_template("main.html")
    return HttpResponse(template.render())




def staff(request):
    staff = StaffUnit.objects.all().values()
    template = loader.get_template("staff.html")
    context = {
        'staff': staff,
    }

    return HttpResponse(template.render(context, request))


def unit_info(request, id):
    unit = StaffUnit.objects.get(id=id)
    template = loader.get_template("unit-info.html")
    context = {
        'unit': unit,
    }

    return HttpResponse(template.render(context, request))
