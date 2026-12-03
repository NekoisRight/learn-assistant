from django.http import JsonResponse
from .models import Article

def article_list(request):
    articles = Article.objects.all() # pyright: ignore
    data = []
    
    for article in articles:
        data.append({
            "id": article.id,
            "title": article.title,
            "level": article.level,
            "source": article.source,
        })

    return JsonResponse(data,safe=False)
