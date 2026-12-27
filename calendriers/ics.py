"""Écriture de fichiers iCalendar (RFC 5545), commune à tous les calendriers."""

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Evenement:
    """Événement sur une journée entière."""

    uid: str  # doit rester stable d'une génération à l'autre
    jour: date
    titre: str
    description: str = ""


def _echapper(texte: str) -> str:
    return (
        texte.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def _plier(ligne: str) -> str:
    """Coupe une ligne à 75 octets au plus, sans casser un caractère UTF-8."""
    morceaux, courant, taille = [], "", 0
    for caractere in ligne:
        octets = len(caractere.encode("utf-8"))
        if taille + octets > 75:
            morceaux.append(courant)
            courant, taille = " ", 1
        courant += caractere
        taille += octets
    return "\r\n".join([*morceaux, courant])


def generer(nom: str, description: str, evenements: list[Evenement]) -> str:
    lignes = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//hrenaud//calendriers-ics//FR",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{_echapper(nom)}",
        f"X-WR-CALDESC:{_echapper(description)}",
        "REFRESH-INTERVAL;VALUE=DURATION:P7D",
        "X-PUBLISHED-TTL:P7D",
    ]
    for e in evenements:
        lignes += [
            "BEGIN:VEVENT",
            f"UID:{e.uid}",
            # Valeur fixe : le fichier ne change que si les données changent.
            "DTSTAMP:20260101T000000Z",
            f"DTSTART;VALUE=DATE:{e.jour:%Y%m%d}",
            f"DTEND;VALUE=DATE:{e.jour + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{_echapper(e.titre)}",
            f"DESCRIPTION:{_echapper(e.description)}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lignes.append("END:VCALENDAR")
    return "\r\n".join(_plier(ligne) for ligne in lignes) + "\r\n"
