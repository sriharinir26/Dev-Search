from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Profile
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm
# Create your views here.

def profiles(request):
    profiles=Profile.objects.all()
    context={'profiles':profiles}
    return render(request,'profiles.html',context)

def userProfile(request,pk):
    Profiles=Profile.objects.get(id=pk)
    context={'profile':Profiles}
    return render(request,'UserProfile.html',context)

def loginUser(request):
    if request.user.is_authenticated:
        return redirect('profiles')

    if request.method == 'POST':
        user=request.POST['username']
        passwd=request.POST['password']
        try:
            user = authenticate(request, username=user, password=passwd)
        except:
            messages.error(request,'Username does not exist')
        user=authenticate(request,username=user,password=passwd)
        if user is not None:
            login(request,user)
            return redirect('profiles')
        else:
            messages.error(request,'Username OR password is incorrect')
    return render(request,'login_register.html')


def logoutUser(request):
    logout(request)
    messages.success(request,'User was logged out!')
    return redirect('login')


def registerUser(request):
    page="register"
    form=CustomUserCreationForm()

    if request.method == 'POST':
        form=CustomUserCreationForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.username=user.username.lower()
            user.save()

            messages.success (request,'User account was created!')

            login(request,user)
            return redirect('profiles')
        else :
            messages.error (request,'An error has occurred during registration')            

    context={'page':page,'form':form}
    return render(request,'login_register.html',context)
