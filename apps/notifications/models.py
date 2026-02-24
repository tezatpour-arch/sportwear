# apps/notifications/models.py
from django.db import models

class Notification(models.Model):
    LEVEL_CHOICES = [
        ('info', 'اطلاع'),
        ('warning', 'هشدار'),
        ('danger', 'خطر'),
    ]

    message = models.CharField(max_length=255)
    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='info'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message   # ❗ title نداشتی، این مهمه