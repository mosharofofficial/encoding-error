from django.shortcuts import render, redirect
from myApp.models import *


def indexPage(request):
    return render(request, 'test.html')

# faculty


def facultyPage(request):
    return render(request, 'faculty.html', {
        "faculty": FacultyModel.objects.all()
    })


def facultyAddPage(request):
    if request.method == "POST":
        FacultyModel.objects.create(
            faculty_name=request.POST.get('faculty_name'),
            designation=request.POST.get('designation'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email')
        )
        return redirect('faculty')
    return render(request, 'facultyAdd.html')


def facultyEditPage(request, id):
    faculty = FacultyModel.objects.get(id=id)
    if request.method == "POST":
        faculty.faculty_name = request.POST.get('faculty_name')
        faculty.designation = request.POST.get('designation')
        faculty.phone = request.POST.get('phone')
        faculty.email = request.POST.get('email')
        return redirect('faculty')
    return render(request, 'facultyEdit.html', {
        'd': faculty
    })


def facultyDelete(request, id):
    FacultyModel.objects.get(id=id).delete()
    return redirect(request, 'faculty.html')

# dept


def deptPage(request):
    return render(request, 'dept.html', {
        'dept': DepartmentModel.objects.all()
    })


def deptAddPage(request):
    if request.method == "POST":
        DepartmentModel.objects.create(
            dept_name=request.POST.get('dept_name'),
            dept_head=request.POST.get('dept_head'),
            description=request.POST.get('description')
        )
        return redirect('dept')
    return render(request, 'deptAdd.html')


def deptEditPage(request, id):
    dept = DepartmentModel.objects.get(id=id)
    if request.method == "POST":
        dept.dept_name = request.POST.get('dept_name')
        dept.dept_head = request.POST.get('dept_head')
        dept.description = request.POST.get('description')
        return redirect('dept')
    return render(request, 'deptEdit.html', {
        'd': dept
    })


def deptDelete(request, id):
    DepartmentModel.objects.get(id=id).delete()
    return redirect(request, 'dept.html')


# sub

def subPage(request):
    return render(request, 'sub.html', {
        'sub': SubjectModel.objects.all()
    })


def subAddPage(request):
    if request.method == "POST":
        SubjectModel.objects.create(
            subject_code=request.POST.get('subject_code'),
            subject_name=request.POST.get('subject_name'),
            credits=request.POST.get('credits')
        )
        return redirect('sub')
    return render(request, 'subAdd.html')


def subEditPage(request, id):
    sub = SubjectModel.objects.get(id=id)
    if request.method == "POST":
        sub.subject_code = request.POST.get('subject_code')
        sub.subject_name = request.POST.get('subject_name')
        sub.credits = request.POST.get('credits')
        return redirect('sub')
    return render(request, 'subEdit.html', {
        'd': sub
    })


def subDelete(request, id):
    SubjectModel.objects.get(id=id).delete()
    return redirect(request, 'sub.html')


# std

def stdPage(request):
    return render(request, 'std.html', {
        'std': StudentModel.objects.all()
    })


def stdAddPage(request):
    if request.method == "POST":
        StudentModel.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            admission_date=request.POST.get('admission_date'),
            image=request.FILES.get('image')
        )
        return redirect('std')
    return render(request, 'stdAdd.html')


def stdEditPage(request, id):
    std = StudentModel.objects.get(id=id)
    if request.method == "POST":
        std.first_name = request.POST.get('first_name')
        std.last_name = request.POST.get('last_name')
        std.admission_date = request.POST.get('admission_date')
        std.image = request.FILES.get('image')
        return redirect('std')
    return render(request, 'stdEdit.html')


def stdDelete(request, id):
    StudentModel.objects.get(id=id).delete()
    return redirect(request, 'std.html')
