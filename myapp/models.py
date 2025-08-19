from django.db import models

class Contract(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    desc = models.TextField()

    def __str__(self):
        return self.name