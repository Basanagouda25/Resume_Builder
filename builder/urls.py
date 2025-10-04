from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    path('', lambda request: redirect('builder')),  # Redirect root to builder
    path('builder/', views.builder, name='builder'),
    path('resume/<int:resume_id>/', views.resume_view, name='resume_view'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('register/', views.register, name='register'),
    path('add_skill/', views.add_skill, name='add_skill'),
    path('add-project/', views.add_project, name='add_project'),
    path('resume/<int:resume_id>/pdf/', views.resume_pdf, name='resume_pdf'),
    path('resume/', lambda request: redirect('builder')),

]
