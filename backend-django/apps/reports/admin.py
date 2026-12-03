from django.contrib import admin
from .models import Report

class ReportAdmin(admin.ModelAdmin):
    list_display = ("student",
                    "overall_score",
                    "summary","created_at")
    list_filter = ("overall_score",)
    readonly_fields = (
        "grammar_issues",
        "vocab_suggestions",
        "expression_upgrades",
        "task_completion",
    )

admin.site.register(Report,ReportAdmin)
