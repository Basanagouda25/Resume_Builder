from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'skills'  

    def __str__(self) -> str:
        return self.name



class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    technology_used = models.TextField()

    class Meta:
        db_table = 'projects'

    def __str__(self):
        return self.name



class Resume(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    about = models.TextField(blank=True, null=True)
    skills = models.ManyToManyField(Skill, blank=True)
    projects = models.ManyToManyField(Project, blank=True)
    experience = models.TextField(blank=True, null=True)
    education = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

