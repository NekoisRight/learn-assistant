from django.db import models

class Mistake(models.Model):
    student = models.ForeignKey(
        "accounts.Student",
        on_delete=models.CASCADE,
        related_name="mistakes"
    )
    session = models.ForeignKey(
        "learning_sessions.Session",
        on_delete=models.CASCADE,
        related_name="mistakes"
    )

    original = models.TextField()
    corrected = models.TextField()
    reason = models.CharField(max_length=500)
    category = models.CharField(max_length=50,default="grammar")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.original[:20]} -> {self.corrected[:20]}"