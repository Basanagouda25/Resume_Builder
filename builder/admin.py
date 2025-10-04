from django.contrib import admin
from .models import Resume, Skill, Project


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name']   # Only show skill names
    search_fields = ['name']  # Search by skill name


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'technology_used']  # Show only important fields
    search_fields = ['name', 'technology_used']


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']  # Only key resume details
    search_fields = ['name', 'email', 'phone']
    filter_horizontal = ('skills', 'projects')  # For easy selection of ManyToMany fields
