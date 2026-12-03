from django.db import models

class Report(models.Model):
    session = models.ForeignKey(
        "learning_sessions.Session",
        on_delete=models.CASCADE,
        related_name="reports"
    )
    student = models.ForeignKey(
        "accounts.Student",
        on_delete=models.CASCADE,
        related_name="reports"
    )

    grammar_issues = models.JSONField(default=list)
    vocab_suggestions = models.JSONField(default=list)
    expression_upgrades = models.JSONField(default=list)
    task_completion = models.JSONField(default=dict)

    overall_score = models.IntegerField(default=0)
    summary = models.CharField(max_length=500,default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"报告 {self.id} ({self.overall_score}分)"