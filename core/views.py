from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Profile, Skill, Experience, Project, Certification, Achievement, ContactMessage


def home(request):
    profile = Profile.objects.first()
    featured_projects = Project.objects.filter(is_featured=True, is_published=True)[:3]
    all_projects = Project.objects.filter(is_published=True)
    experiences = Experience.objects.all()
    skills = Skill.objects.all()
    certifications = Certification.objects.all()
    achievements = Achievement.objects.all()

    # Group skills by category
    skill_categories = {}
    category_map = dict(Skill.CATEGORY_CHOICES)
    for skill in skills:
        cat_label = category_map.get(skill.category, skill.category)
        if cat_label not in skill_categories:
            skill_categories[cat_label] = []
        skill_categories[cat_label].append(skill)

    # Group projects by category
    project_categories = {}
    cat_map = dict(Project.CATEGORY_CHOICES)
    for project in all_projects:
        cat_label = cat_map.get(project.category, project.category)
        if cat_label not in project_categories:
            project_categories[cat_label] = []
        project_categories[cat_label].append(project)

    context = {
        'profile': profile,
        'featured_projects': featured_projects,
        'all_projects': all_projects,
        'project_categories': project_categories,
        'experiences': experiences,
        'skill_categories': skill_categories,
        'certifications': certifications,
        'achievements': achievements,
    }
    return render(request, 'core/home.html', context)


@require_POST
def contact(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()

    if not all([name, email, subject, message]):
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'error': 'All fields are required.'})
        messages.error(request, 'All fields are required.')
        return redirect('home')

    ContactMessage.objects.create(
        name=name,
        email=email,
        subject=subject,
        message=message
    )

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'message': "Thanks! I'll get back to you soon."})

    messages.success(request, "Message sent! I'll get back to you soon.")
    return redirect('home')
