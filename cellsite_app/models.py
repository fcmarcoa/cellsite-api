from django.db import models

class CellSite(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    technology = models.CharField(
        max_length=20,
        choices=[("4G", "4G"), ("5G", "5G")],
    )
    sectors = models.IntegerField(default=3)
    status = models.CharField(max_length=20, default="Active")

    def __str__(self):
        return self.name


class Alarm(models.Model):
    site = models.ForeignKey(CellSite, on_delete=models.CASCADE, related_name="alarms")
    severity = models.CharField(
        max_length=20,
        choices=[("Critical", "Critical"), ("Major", "Major"), ("Minor", "Minor")],
    )
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.severity} - {self.site.name}"