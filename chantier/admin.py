from django.contrib import admin

from .models import (
    Chantier,
    EtapeTravaux
)

admin.site.register(Chantier)
admin.site.register(EtapeTravaux)