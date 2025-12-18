from rest_framework import serializers
from .models import Dataset, DataPoint

class DataPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = DataPoint
        fields = ['id', 'timestamp', 'value']

class DatasetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dataset
        fields = ['id','name', 'description', 'created_at', 'updated_at', 'file_path', 'file_size', 'row_count']

class DatasetDetailSerializer(DatasetSerializer):
    datapoints = DataPointSerializer(many=True, read_only=True)

    class Meta(DatasetSerializer.Meta):
        fields = DatasetSerializer.Meta.fields + ['datapoints']