from django.shortcuts import render
from .models import CkUsers,FileProgress




def home(request):
    ckusers=CkUsers.objects.all()

    return render(request,'index.html', {"users": ckusers})

# Create your views here.


def progress(request):
    file_update=FileProgress.objects.all()

    return render(request,'update.html',{"update":file_update})


def portal(request):
    return render (request,'portal.html')

