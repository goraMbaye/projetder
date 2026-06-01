from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Chantier, EtapeTravaux


ETAPES_PAR_DEFAUT = [

    {
        'nom': 'Appui',
        'date_prevue': '2026-05-01',
        'ordre': 1,
    },

    {
        'nom': 'Ferraillage',
        'date_prevue': '2026-05-03',
        'ordre': 2,
    },

    {
        'nom': 'Implantation',
        'date_prevue': '2026-05-04',
        'ordre': 3,
    },

    {
        'nom': 'Creusage',
        'date_prevue': '2026-05-04',
        'ordre': 4,
    },

    {
        'nom': 'Fondation',
        'date_prevue': '2026-05-08',
        'ordre': 5,
    },

    {
        'nom': 'Remblais',
        'date_prevue': '2026-05-11',
        'ordre': 6,
    },

    {
        'nom': 'Dallage au sol',
        'date_prevue': '2026-05-14',
        'ordre': 7,
    },

    {
        'nom': 'Construction',
        'date_prevue': '2026-05-16',
        'ordre': 8,
    },

    {
        'nom': 'Coffrage et coulage poteaux',
        'date_prevue': '2026-05-18',
        'ordre': 9,
    },

    {
        'nom': 'Coffrage linteaux',
        'date_prevue': '2026-05-20',
        'ordre': 10,
    },

    {
        'nom': 'Coulage linteaux',
        'date_prevue': '2026-05-21',
        'ordre': 11,
    },

    {
        'nom': 'Coffrage chainage',
        'date_prevue': '2026-05-23',
        'ordre': 12,
    },

    {
        'nom': 'Coulage chainage',
        'date_prevue': '2026-05-24',
        'ordre': 13,
    },

    {
        'nom': 'Coffrage plancher',
        'date_prevue': '2026-05-25',
        'ordre': 14,
    },

    {
        'nom': 'Electricité',
        'date_prevue': '2026-05-27',
        'ordre': 15,
    },

    {
        'nom': 'Coulage dalle',
        'date_prevue': '2026-05-28',
        'ordre': 16,
    },

    {
        'nom': 'Creusage fosse septique',
        'date_prevue': '2026-05-28',
        'ordre': 17,
    },

    {
        'nom': 'Construction fosse',
        'date_prevue': '2026-05-29',
        'ordre': 18,
    },

    {
        'nom': 'Coulage fosse',
        'date_prevue': '2026-05-30',
        'ordre': 19,
    },

    {
        'nom': 'Plomberie',
        'date_prevue': '2026-05-31',
        'ordre': 20,
    },

    {
        'nom': 'Construction porte principal',
        'date_prevue': '2026-06-01',
        'ordre': 21,
    },

    {
        'nom': 'Crépissage',
        'date_prevue': '2026-06-03',
        'ordre': 22,
    },

    {
        'nom': 'Menuiserie métallique',
        'date_prevue': '2026-06-13',
        'ordre': 23,
    },

    {
        'nom': 'Charpante',
        'date_prevue': '2026-06-16',
        'ordre': 24,
    },

    {
        'nom': 'Carrelage peinture',
        'date_prevue': '2026-06-16',
        'ordre': 25,
    },

    {
        'nom': 'Terrassement du champ',
        'date_prevue': '2026-06-16',
        'ordre': 26,
    },

    {
        'nom': 'Labourage',
        'date_prevue': '2026-06-18',
        'ordre': 27,
    },

    {
        'nom': 'Creusage bassin de reprise',
        'date_prevue': '2026-06-20',
        'ordre': 28,
    },

    {
        'nom': 'Installation système d’irrigation',
        'date_prevue': '2026-06-24',
        'ordre': 29,
    },

    {
        'nom': 'Installation système solaire',
        'date_prevue': '2026-06-25',
        'ordre': 30,
    },

    {
        'nom': 'Clôture grillage',
        'date_prevue': '2026-06-25',
        'ordre': 31,
    },

    {
        'nom': 'Bétonnage porte d’entrée',
        'date_prevue': '2026-06-30',
        'ordre': 32,
    },
]


@receiver(post_save, sender=Chantier)
def create_default_steps(sender, instance, created, **kwargs):

    if created:

        for etape in ETAPES_PAR_DEFAUT:

            EtapeTravaux.objects.create(
                chantier=instance,
                nom=etape['nom'],
                date_prevue=etape['date_prevue'],
                ordre=etape['ordre'],
            )