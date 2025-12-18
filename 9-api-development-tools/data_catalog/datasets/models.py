from django.db import models

class Dataset(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    file_path = models.CharField(max_length=255)
    file_size = models.IntegerField()  # in bytes
    row_count = models.IntegerField()

class DataPoint(models.Model):
    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE, related_name='datapoints')
    timestamp = models.DateTimeField()
    value = models.FloatField()