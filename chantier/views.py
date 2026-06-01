from rest_framework import viewsets

from .models import (
    Chantier,
    EtapeTravaux
)

from .serializers import (
    ChantierSerializer,
    EtapeTravauxSerializer
)


class ChantierViewSet(viewsets.ModelViewSet):

    queryset = Chantier.objects.all()
    serializer_class = ChantierSerializer


class EtapeTravauxViewSet(viewsets.ModelViewSet):

    queryset = EtapeTravaux.objects.all()
    serializer_class = EtapeTravauxSerializer