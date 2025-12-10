from django.db import models
from account.models import Account

class AIAnswer(models.Model):
    prompt = models.TextField()
    user = models.ForeignKey(Account, on_delete=models.CASCADE)
    openai_answer = models.JSONField()
    img = models.URLField()
    role = models.CharField()
    date = models.DateTimeField(auto_now_add=True, auto_now=True)
    
