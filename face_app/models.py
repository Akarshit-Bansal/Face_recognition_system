from django.db import models

class FaceData(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='known_faces/')

    def __str__(self):
        return self.name
