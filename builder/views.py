from django.shortcuts import render, redirect, get_object_or_404
from .models import Resume, Skill, Project
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Resume   


@login_required(login_url='/login/')
def builder(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        about = request.POST.get('about')
        experience = request.POST.get('experience')
        education = request.POST.get('education')

        resume = Resume.objects.create(
            name=name,
            age=age,
            email=email,
            phone=phone,
            address=address,
            about=about,
            experience=experience,
            education=education
        )

        request.session['resume_id'] = resume.id  # store in session
        return redirect('/add_skill/')

    return render(request, 'builder.html')



@login_required(login_url='/login/')
def resume_view(request, resume_id):
    resume = Resume.objects.get(id=resume_id)
    request.session['resume_id'] = resume_id  # store for future use
    return render(request, 'resume_view.html', {'resume': resume})


def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid Username')
            return redirect('/login/')

        user = authenticate(username=username, password=password)
        if user is None:
            messages.error(request, 'Invalid Password')
            return redirect('/login/')
        else:
            login(request, user)
            return redirect('/')  # Always go to home page after login

    return render(request, 'login.html')




def logout_page(request):
    logout(request)
    return redirect('/login/')


def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.filter(username=username)
        if user.exists():
            messages.info(request, 'Username already taken')
            return redirect('/register/')

        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username
        )
        user.set_password(password)
        user.save()

        messages.info(request, 'Account Created Successfully! Please log in.')
        return redirect('/login/')
    return render(request, 'register.html')


from .models import Skill
from django.contrib import messages

@login_required(login_url='/login/')
def add_skill(request):
    resume_id = request.session.get('resume_id')
    resume = Resume.objects.get(id=resume_id)

    if request.method == 'POST':
        new_skill = request.POST.get('name')
        if new_skill:
            skill_obj, created = Skill.objects.get_or_create(name=new_skill)
            resume.skills.add(skill_obj)
            messages.success(request, f'Skill "{new_skill}" added successfully!')

    skills = resume.skills.all()  # Pass existing skills
    return render(request, 'add_skill.html', {'skills': skills})



@login_required(login_url='/login/')
def add_project(request):
    resume_id = request.session.get('resume_id')
    if not resume_id:
        messages.error(request, "Please create or select a resume first.")
        return redirect('builder')  # Redirect to resume builder

    resume = Resume.objects.get(id=resume_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        technology = request.POST.get('technology_used')

        if name and description and technology:
            project_obj = Project.objects.create(
                name=name,
                description=description,
                technology_used=technology
            )
            resume.projects.add(project_obj)
            messages.success(request, f'Project "{name}" added successfully!')

    projects = resume.projects.all()
    return render(request, 'add_project.html', {'projects': projects, 'resume_id': resume_id})






def resume_pdf(request, resume_id):
    # resume object
    resume = get_object_or_404(Resume, id=resume_id)

    #template
    template_path = 'resume_pdf.html'
    context = {'resume': resume}
    template = get_template(template_path)
    html = template.render(context)

    # PDF 
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.name}_resume.pdf"'

    # Generate PDF
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF <pre>' + html + '</pre>')
    return response





