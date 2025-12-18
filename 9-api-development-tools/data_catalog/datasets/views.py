from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Dataset, DataPoint
from .serializers import DatasetSerializer, DatasetDetailSerializer, DataPointSerializer
from django.db.models import Avg, Max, Min
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class DatasetViewSet(viewsets.ModelViewSet):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return DatasetDetailSerializer
        return DatasetSerializer

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        dataset = self.get_object()
        stats = dataset.datapoints.aggregate(
            avg_value=Avg('value'),
            max_value=Max('value'),
            min_value=Min('value')
        )
        return Response(stats)

class DataPointViewSet(viewsets.ModelViewSet):
    queryset = DataPoint.objects.all()
    serializer_class = DataPointSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ['dataset', 'timestamp']