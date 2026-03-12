from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
from django.db import models


class MeningIsmim(models.Model):
    ism = models.CharField(max_length=50)

    def __str__(self):
        return self.ism


class MeningFamilyam(models.Model):
    familya = models.CharField(max_length=50)

    def __str__(self):
        return self.familya


class University(models.Model):
    university_nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.university_nomi


class Yoshim(models.Model):
    yosh = models.IntegerField()

    def __str__(self):
        return str(self.yosh)
