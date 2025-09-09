

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model


class order(models.Model):
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='orders'
    )

    def __str__(self):
        return f"Order #{self.id} by {self.user}"