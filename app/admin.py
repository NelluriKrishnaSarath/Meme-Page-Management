from django.contrib import admin
from .models import Meme

@admin.register(Meme)
class MemeAdmin(admin.ModelAdmin):
    list_display = ('id', 'meme_type', 'language', 'year')
