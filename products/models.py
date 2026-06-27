from django.db import models

# Create your models here.
class Product(models.Model):
    product_name = models.CharField(max_length=255)
    product_description = models.TextField(blank=True, default='')
    category = models.CharField(max_length=100, db_index=True)  # index for fast filtering
    tags = models.JSONField(default=list)

    def __str__(self):
        return f"{self.product_name} ({self.category})"

    class Meta:
        indexes = [
            models.Index(fields=['category']),
        ]