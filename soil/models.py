from django.db import models

class SoilData(models.Model):
    farmer_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    moisture = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer_name} - {self.moisture}"
