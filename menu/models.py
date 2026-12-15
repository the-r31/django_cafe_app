from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Taom(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
    )
    tavsifi = models.TextField(blank=True)

    class Meta:
        ordering = ['nomi', 'pk']
        verbose_name = 'taom'
        verbose_name_plural = 'taomlar'

    def __str__(self):
        return self.nomi
