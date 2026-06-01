from django.db import models


class Chantier(models.Model):

    nom = models.CharField(max_length=255)
    lieu = models.CharField(max_length=255)

    date_debut = models.DateField()
    date_fin_prevue = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom


class EtapeTravaux(models.Model):

    STATUT_CHOICES = [
        ('prevu', 'Prévu'),
        ('encours', 'En cours'),
        ('termine', 'Terminé'),
        ('retard', 'Retard'),
    ]

    chantier = models.ForeignKey(
        Chantier,
        on_delete=models.CASCADE,
        related_name='etapes'
    )

    nom = models.CharField(max_length=255)

    ordre = models.IntegerField(default=0)

    date_prevue = models.DateField()

    date_reelle = models.DateField(
        null=True,
        blank=True
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='prevu'
    )

    observation = models.TextField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.chantier.nom} - {self.nom}"