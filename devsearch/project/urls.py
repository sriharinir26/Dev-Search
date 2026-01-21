from django.contrib import admin
from django.urls import path,include
from django.http import HttpResponse
from . import views


urlpatterns = [
    path('',views.projects,name='projects'),
    path("project/<str:i>",views.project,name='project'),
    path('create_project/',views.createProject,name='createProject'),
    path('updateproject/<str:i>',views.updateProject,name='updateProject'),
    path('delete_project/<str:i>',views.deleteProject,name='deleteproject'),
    
]
