from django.shortcuts import render
from .models import Meme

def index(request):
    memes = Meme.objects.all()

    # Get filters from URL
    search_query = request.GET.get('search', '').strip()
    language_filter = request.GET.get('language', '').strip()
    year_filter = request.GET.get('year', '').strip()
    type_filter = request.GET.get('type', '').strip()

    # Apply filters
    if language_filter:
        memes = memes.filter(language=language_filter)

    if year_filter:
        memes = memes.filter(year=year_filter)

    if type_filter:
        memes = memes.filter(meme_type=type_filter)

    # (Optional) Search logic – currently by year or language text
    if search_query:
        memes = memes.filter(
            year__icontains=search_query
        )

    # Data for dropdowns
    years = Meme.objects.values_list('year', flat=True).distinct().order_by('-year')
    languages = Meme.LANGUAGE_CHOICES

    context = {
        'memes': memes,
        'languages': languages,
        'years': years,
        'language_filter': language_filter,
        'year_filter': year_filter,
        'type_filter': type_filter,
        'search_query': search_query,
    }

    return render(request, 'index.html', context)

def search(request):
    memes = Meme.objects.all()

    language = request.GET.get('language')
    year = request.GET.get('year')
    meme_type = request.GET.get('type')

    if language:
        memes = memes.filter(language=language)

    if year:
        memes = memes.filter(year=year)

    if meme_type:
        memes = memes.filter(meme_type=meme_type)

    return render(request, 'search.html', {'memes': memes})
