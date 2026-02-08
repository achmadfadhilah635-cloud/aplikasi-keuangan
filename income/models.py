from django.db import models
from django.utils.timezone import now
from django.contrib.auth.models import User


class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    amount = models.FloatField()
    date = models.DateTimeField(default=now)
    description = models.TextField(help_text="Write Your Income Description.")
    sources = models.CharField(max_length=200)

    def __str__(self):
        return str(self.amount)

    class Meta:
        ordering = [
            "-date",
        ]
        verbose_name_plural = "Income"


class Bill(models.Model):
    """Model untuk Tagihan/Kwitansi"""
    STATUS_CHOICES = [
        ('paid', 'Lunas'),
        ('unpaid', 'Belum Lunas'),
    ]
    
    CATEGORY_CHOICES = [
        ('listrik', 'Listrik'),
        ('air', 'Air'),
        ('internet', 'Internet'),
        ('telepon', 'Telepon'),
        ('sewa', 'Sewa'),
        ('lainnya', 'Lainnya'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200, help_text="Nama tagihan")
    amount = models.FloatField()
    date = models.DateTimeField(default=now)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='lainnya')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='unpaid')
    description = models.TextField(blank=True, null=True, help_text="Keterangan tambahan")

    def __str__(self):
        return f"{self.title} - Rp {self.amount}"

    class Meta:
        ordering = ["-date"]
        verbose_name_plural = "Bills"
