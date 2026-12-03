from django.db import models

class Vocab(models.Model):
    student = models.ForeignKey(
        "accounts.Student",
        on_delete=models.CASCADE,
        related_name="vocabs"
    )
    session = models.ForeignKey(
        "learning_sessions.Session",
        on_delete=models.CASCADE,
        related_name="vocabs"
    )
    word = models.CharField(max_length=100)
    meaning = models.CharField(max_length=255)
    example = models.TextField(default="")
    review_count = models.IntegerField(default=0) 
    mastered=models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.word