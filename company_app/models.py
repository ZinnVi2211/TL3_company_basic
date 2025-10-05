from django.db import models


# Create your models here.
class Portfolio(models.Model):
    image = models.TextField()
    name = models.CharField()
    content = models.CharField()

    def __str__(self):
        return self.name


class Team(models.Model):
    image = models.TextField()
    name = models.CharField()
    role = models.CharField()

    def __str__(self):
        return self.name
