from django.shortcuts import render, redirect
from .models import Student

def student_create(request):

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        place = request.POST.get('place')
        address = request.POST.get('address')
        age = request.POST.get('age')
        course = request.POST.get('course')
        profile_picture = request.FILES.get(
            'profile_picture'
        )

        Student.objects.create(
            full_name=full_name,
            place=place,
            address=address,
            age=age,
            course=course,
            profile_picture=profile_picture
        )

        return redirect('student_list')

    return render(
        request,
        'students/create.html'
    )

def student_list(request):

    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(
        request,
        'students/list.html',
        context
    )

def student_update(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.full_name = request.POST.get(
            'full_name'
        )
        student.place = request.POST.get(
            'place'
        )
        student.address = request.POST.get(
            'address'
        )
        student.age = request.POST.get(
            'age'
        )
        student.course = request.POST.get(
            'course'
        )

        if request.FILES.get(
            'profile_picture'
        ):
            student.profile_picture = request.FILES.get(
                'profile_picture'
            )

        student.save()

        return redirect(
            'student_list'
        )

    context = {
        'student': student
    }

    return render(
        request,
        'students/update.html',
        context
    )

def student_delete(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.delete()
        return redirect(
            'student_list'
        )

    context = {
        'student': student
    }

    return render(
        request,
        'students/delete.html',
        context
    )