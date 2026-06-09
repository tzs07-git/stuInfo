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

# delete process

def delete_student(request, id):
    student = stuModel.objects.get(id=id)
    student.delete()

    return redirect('stushow')

# update process

def update_student(request,id):
    upstu = stuModel.objects.get(id = id)

    if request.method == 'POST':

        upstu.stu_name = request.POST.get('stu_name')
        upstu.stu_age = request.POST.get('stu_age')
        upstu.stu_dept = request.POST.get('stu_dept')

        upstu.save()

        return redirect('stushow')

    context = {
        'student': upstu,
    }

    return render(request,'studentform.html',context)