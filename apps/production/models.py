from django.db import models
from apps.orders.models import Order

class Production(models.Model):
    STAGE_CHOICES = (
        ('cut', 'برش'),
        ('sew', 'دوخت'),
        ('print', 'چاپ'),
    )

    STATUS_CHOICES = (
        ('waiting', 'در انتظار'),
        ('working', 'در حال انجام'),
    )

    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    @property
    def status_class(self):
        return 'working' if self.status == 'working' else 'waiting'
