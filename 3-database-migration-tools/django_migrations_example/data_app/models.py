from django.db import models

class DataSource(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField(max_length=500)
    type = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class RawData(models.Model):
    source = models.ForeignKey(DataSource, on_delete=models.CASCADE)
    timestamp = models.DateTimeField()
    content = models.TextField()
    data_quality = models.FloatField(null=True)

    def __str__(self):
        return f"Data from {self.source.name} at {self.timestamp}"
    
class ProcessedData(models.Model):
    raw_data = models.ForeignKey(RawData, on_delete=models.CASCADE)
    processed_content = models.TextField()
    processing_timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Processed data for {self.raw_data}"    