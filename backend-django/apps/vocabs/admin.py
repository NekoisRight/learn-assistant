from django.contrib import admin
from .models import Vocab

class VocabAdmin(admin.ModelAdmin):
    list_display = ("word",
                    "meaning",
                    "student",
                    "review_count",
                    "mastered")
    list_filter = ("mastered",)
    search_fields = ("word",)

admin.site.register(Vocab,VocabAdmin)
