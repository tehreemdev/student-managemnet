from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# Read: list all students
def student_list(request):
    students = Student.objects.all().order_by("name")
    return render(request, "students/list.html", {"students": students})

# Create: add a new student
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("students:list")
    else:
        form = StudentForm()
    return render(request, "students/form.html", {"form": form, "title": "Add Student"})

# Update: edit existing student
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("students:list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/form.html", {"form": form, "title": "Edit Student"})

# Delete: confirm and delete
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        return redirect("students:list")
    return render(request, "students/confirm_delete.html", {"student": student})
