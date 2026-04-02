from django.db import models

class Issue(models.Model):
    CATEGORY_CHOICES = [
        ('Water', 'Water'),
        ('Electricity', 'Electricity'),
        ('Road', 'Road'),
        ('Waste', 'Waste'),
    ]
    STATUS_CHOICES = [
        ('Reported', 'Reported'),
        ('In Progress', 'In Progress'),
        ('Fixed', 'Fixed'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Reported')
    street_address = models.CharField(max_length=255)
    suburb = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='issues/', blank=True, null=True)

    def __str__(self):
        return f"{self.category} at {self.street_address}"
