from django.shortcuts import render,redirect
from stuInfoApp.models import *
# Create your views here.
def stushow(request):
    studata = stuModel.objects.all()

    context = {
        'stutable' : studata,
    }
    return render(request,"studentlist.html",context)


def stuform(request):

    if request.method =='POST':
        stuName = request.POST.get('stu_name')
        stuage = request.POST.get('stu_age')
        studept = request.POST.get('stu_dept')


        student = stuModel(
            stu_name = stuName,
            stu_age = stuage,
            stu_dept = studept,
        )
        student.save()

        return redirect('stuform')

    return render(request,"studentform.html")

def delete_student(request, id):
    student = stuModel.objects.get(id=id)
    student.delete()

    return redirect('stushow')