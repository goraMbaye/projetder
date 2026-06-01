from rest_framework import serializers

from .models import (
    Chantier,
    EtapeTravaux
)


class EtapeTravauxSerializer(serializers.ModelSerializer):

    class Meta:
        model = EtapeTravaux
        fields = '__all__'


class ChantierSerializer(serializers.ModelSerializer):

    etapes = EtapeTravauxSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Chantier
        fields = '__all__'