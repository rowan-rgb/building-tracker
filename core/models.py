from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class City(models.Model):
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "cities"


class User(AbstractUser):
    ROLE_CHOICES = (
        ("city", "City User"),
        ("admin", "Admin"),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="city")
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.username
    
class Building(models.Model):
    CLASS_CHOICES = (
        ("residential", "Residential"),
        ("commercial", "Commercial"),
        ("public", "Public"),
        ("other", "Other"),
    )

    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name="buildings")
    name = models.CharField(max_length=200)
    street_address = models.TextField()
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        validators=[MinValueValidator(-90), MaxValueValidator(90)]
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        validators=[MinValueValidator(-180), MaxValueValidator(180)]
    )
    classification = models.CharField(max_length=20, choices=CLASS_CHOICES)
    occupants = models.IntegerField(validators=[MinValueValidator(0)])
    photo_url = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.city.name})"