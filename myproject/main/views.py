from django.shortcuts import render
from django.http import HttpResponse

students=[
    {"name":"sakshi","marks":85},
    {"name":"shikha","marks":35},
    {"name":"ashu","marks":45}
    ]
def get_grade(marks):
    if marks>=40:
        return "pass"
    else:
        return "fail"
def home(request):
    response=""
    for i in students:
        response+=i["name"]+"=>"+get_grade(i["marks"])+"<br>"
    return HttpResponse(response)


# Create your views here.
