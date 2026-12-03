from django.shortcuts import render,redirect
from myapp.models import Student
from myapp.forms import StudentForm

# Create your views here.
def display(request):
    s=Student.objects.all()
    d={'stud':s}
    return render(request,'indix.html',d)

def insert_view(request):
    f=StudentForm()
    if request.method=="POST":
        f=StudentForm(request.POST)
        if f.is_valid():
            f.save(commit=True)
        return redirect('/')
    d={'form':f}
    return render(request,'insert.html',d)

def update_view(request,id):
    s=Student.objactes.get(id=id)
    if request.method=="POST":
        
        f=StudentForm(request.POST,instance=s)
        if f.is_valid():
            f.save(commit=True)
        return redirect('/')
    f=StudentForm(instance=s)
    d={'form':f}
    return render(request,'update.html',d)





