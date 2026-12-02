from django.contrib import admin
from .models import Article
from apps.scenes.models import Scene

class SceneInline(admin.TabularInline):
    model = Scene
    extra = 1
    fields =("title","goal")

class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title","level","source","created_at")
    search_fields = ("title",)
    list_filter = ("level",)
    readonly_fields = ("content","created_at")
    inlines = [SceneInline,]

admin.site.register(Article,ArticleAdmin)