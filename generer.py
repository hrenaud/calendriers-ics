"""Génère tous les calendriers dans docs/, le dossier publié par GitHub Pages."""

from pathlib import Path

from calendriers import ics, saisons

CALENDRIERS = [saisons]
SORTIE = Path(__file__).parent / "docs"

if __name__ == "__main__":
    for calendrier in CALENDRIERS:
        contenu = ics.generer(
            calendrier.NOM, calendrier.DESCRIPTION, calendrier.evenements()
        )
        (SORTIE / calendrier.FICHIER).write_bytes(contenu.encode("utf-8"))
        print(f"docs/{calendrier.FICHIER}")
