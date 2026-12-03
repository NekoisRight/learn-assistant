from django.contrib import admin
from .models import Mistake

class MistakeAdmin(admin.ModelAdmin):
    list_display = ("student",
                    "category",
                    "original",
                    "corrected",
                    "created_at")
    list_filter = ("category",)

admin.site.register(Mistake,MistakeAdmin)
