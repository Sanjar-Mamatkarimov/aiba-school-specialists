from django.db import models


class About(models.Model):
    history_text = models.TextField()
    mission_text = models.TextField()
    director_name = models.CharField(max_length=255)
    director_speech = models.TextField()
    director_image = models.ImageField(upload_to='about/')


class Teacher(models.Model):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    bio = models.TextField()
    image = models.ImageField(upload_to='teachers/')


class Document(models.Model):
    TYPE_CHOICES = (
        ('standard', 'Standard'),
        ('license', 'License'),
    )

    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='documents/')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)


class Infrastructure(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='infrastructure/')


class Resource(models.Model):
    title = models.CharField(max_length=255)
    link = models.URLField()
    type = models.CharField(max_length=20)


class Vacancy(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)