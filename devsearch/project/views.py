from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import Project
from .form import projectForm


def projects(request):
    data=Project.objects.all()
    context={"value":data}
    return render(request, 'projects.html',context)

def project(request,i):
    data=Project.objects.get(id=i)
    context={"Project":data}
    return render(request,'project.html',context)

def createProject(request):
    form=projectForm()
    if request.method=='POST':
        form=projectForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('projects')
    context = {'forms':form}
    return render(request,'create_project.html',context)

def updateProject(request,i):
    data = Project.objects.get(id=i)
    form = projectForm(instance=data)
    if request.method=="POST":
        a=projectForm(request.POST,request.FILES,instance=data)
        if a.is_valid():
            a.save()
            return redirect('projects')
    context = {'forms':form}
    return render(request,'create_project.html',context)   

def deleteProject(request,i):
    project=Project.objects.get(id=i)
    if request.method=="POST":
        project.delete()
        return redirect('projects')
    return render(request,'delete_project.html')



















#  project={}
#     for x in projectlist:
#         if x["id"]==int(i):
#             project=x