# apps/orders/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'جدید'),
        ('production', 'در حال تولید'),
        ('ready', 'آماده تحویل'),
        ('done', 'تکمیل شده'),
    ]

    title = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    delivery_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title