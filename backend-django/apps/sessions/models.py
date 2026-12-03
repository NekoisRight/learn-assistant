from django.db import models

class Session(models.Model):
    student = models.ForeignKey(
        "accounts.Student",
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    article = models.ForeignKey(
        "articles.Article",
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    scene = models.ForeignKey(
        "scenes.Scene",
        on_delete=models.CASCADE,
        related_name="sessions"
    )

    status = models.CharField(max_length=20,default="active")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"会话{self.id}"

class Message(models.Model):
    session = models.ForeignKey(
        "learning_sessions.Session",
        on_delete=models.CASCADE,
        related_name="messages"
    )

    role = models.CharField(max_length=20)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.role}:{self.content[:30]}"