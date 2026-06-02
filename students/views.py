from urllib import request

import django
from django.shortcuts import redirect, render
from .models import Student
from .forms import StudentForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def  home(request):

    students =Student.objects.all()
    return render(request, 'students/home.html', {'students': students})

@login_required
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')
        
            
    
    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {'form': form})


@login_required
def update_student(request, pk):

    student = get_object_or_404(Student, id=pk)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():
            form.save()

            return redirect('home')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/update_student.html',
        {'form': form}
    )

@login_required
def delete_student(request, pk):

    student = get_object_or_404(Student, id=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(
        request, 
        'students/delete_student.html', 
        {'student': student})