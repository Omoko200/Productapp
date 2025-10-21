from django.db import models
from django.utils import timezone


class BaseModel(models.Model):
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.id:
            self.updated_at = timezone.now()
        return super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at', '-updated_at']
        abstract = True

class Category(BaseModel):
    title = models.CharField(max_length=55, unique=True)

class Image(BaseModel):
    image = models.ImageField(upload_to="media")


class Brand(models.Model):
    name = models.CharField(max_length=155, unique=True)
    description = models.TextField(null=True, blank=True)
    image = models.ManyToManyField(Image)


class Product(BaseModel):
    title = models.CharField(max_length=155, unique=True)
    description = models.TextField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, default=0.00, decimal_places=2)
    tag =models.JSONField()
    slug = models.SlugField(unique=True)
    image = models.ManyToManyField(Image)

    class Meta:
        indexes = [models.Index(fields=['title', 'brand', 'category', 'tag']),]

    

# Create your models here.
