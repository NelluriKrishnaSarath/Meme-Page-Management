from django.db import models
from django.core.validators import FileExtensionValidator

class Meme(models.Model):
    LANGUAGE_CHOICES = [
        ('tel', 'Telugu'), ('en', 'English'), ('hi', 'Hindi'),
        ('es', 'Spanish'), ('fr', 'French'), ('de', 'German'), ('other', 'Other'),
    ]

    TYPE_CHOICES = [
        ('image', 'Image'), ('video', 'Video'),
    ]

    meme_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='image')
    media = models.FileField(
        upload_to='memes/',
        blank=True, null=True,
        validators=[FileExtensionValidator(['mp4','webm','mov','avi','mkv','jpg','png','gif'])]
    )
    external_url = models.URLField(blank=True, null=True)
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES, default='tel')
    year = models.IntegerField()

    def __str__(self):
        return f"{self.meme_type} - {self.language} ({self.year})"

    class Meta:
        ordering = ['-year']
