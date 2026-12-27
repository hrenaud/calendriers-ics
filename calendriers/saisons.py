"""Saisons astronomiques en France métropolitaine (heure de Paris)."""

from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import astronomy

from .ics import Evenement

FICHIER = "saisons.ics"
NOM = "Saisons"
DESCRIPTION = "Début des saisons en France (équinoxes et solstices, heure de Paris)"
ANNEES = range(2025, 2051)

PARIS = ZoneInfo("Europe/Paris")
SAISONS = [
    ("printemps", "🌱 Début du printemps", "Équinoxe de mars", "mar_equinox"),
    ("ete", "☀️ Début de l’été", "Solstice de juin", "jun_solstice"),
    ("automne", "🍂 Début de l’automne", "Équinoxe de septembre", "sep_equinox"),
    ("hiver", "❄️ Début de l’hiver", "Solstice de décembre", "dec_solstice"),
]


def instants(annee: int) -> dict[str, datetime]:
    """Instant de début de chaque saison, à l'heure de Paris."""
    calcul = astronomy.Seasons(annee)
    return {
        cle: getattr(calcul, attribut)
        .Utc()
        .replace(tzinfo=timezone.utc)
        .astimezone(PARIS)
        for cle, _, _, attribut in SAISONS
    }


def evenements() -> list[Evenement]:
    resultat = []
    for annee in ANNEES:
        dates = instants(annee)
        for cle, titre, phenomene, _ in SAISONS:
            instant = dates[cle]
            arrondi = instant + timedelta(seconds=30)
            resultat.append(
                Evenement(
                    uid=f"saison-{cle}-{annee}@hrenaud.github.io",
                    jour=instant.date(),
                    titre=titre,
                    description=f"{phenomene} vers {arrondi:%H:%M} (heure de Paris).",
                )
            )
    return resultat
