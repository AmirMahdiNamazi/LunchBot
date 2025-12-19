from django.db import models
from account.models import Account

class AIResponse(models.Model):

    ROLE_CHOICES = [
        ("chef", "Chef"),
        ("cook", "Cook"),
        ("amateur", "Amateur"),
        ("learner", "Learner"),
    ]

    prompt = models.CharField(max_length=200)
    user = models.ForeignKey(Account, on_delete=models.CASCADE)

    openai_answer = models.JSONField()

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    
    client = models.CharField(max_length=20, null=True, blank=True)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prompt[:30]}"

