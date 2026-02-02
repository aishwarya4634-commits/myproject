from django.contrib import admin
from django.urls import path
from . import views   

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('skill/', views.skill, name='skill'),
    path('project/', views.project, name='project'),
]




