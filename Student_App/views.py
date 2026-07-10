from django.shortcuts import render,redirect,get_object_or_404
from .models import Student_Info
# Create your views here.
def home_view(request):
    return render(request,"home.html")

def add_student_view(request):
    if request.method == "POST":
        name = request.POST['name']
        branch = request.POST['branch']
        email = request.POST['email']
        phone_number = request.POST['phone_number']

        student = Student_Info.objects.create(
            name = name,
            branch = branch,
            email = email,
            phone_number = phone_number
        )

        return redirect('display_students')
    return render(request,"add_student.html")


def display_student(request):
    students = Student_Info.objects.all();
    return render(request,"display_students.html",{"students":students})

def delete_student(request,id):
    # student = get_object_or_404(Student_Info,id = id)
    student = Student_Info.objects.get(id=id)
    student.delete()
    return redirect('display_students')



def update_student(request,id):
    # student= get_object_or_404(Student_Info,id=id)
    student = Student_Info.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST["name"]
        student.branch = request.POST["branch"]
        student.email = request.POST['email']
        student.phone_number = request.POST['phone_number']

        student.save()
        return redirect('display_students')
    return redirect("display_students")
