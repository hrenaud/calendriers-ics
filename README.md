# Calendriers ICS

Calendriers auxquels s'abonner, publiés avec GitHub Pages : <https://hrenaud.github.io/calendriers-ics/>

| Calendrier | Contenu | Adresse d'abonnement |
| --- | --- | --- |
| Saisons | Équinoxes et solstices, date à l'heure de Paris, 2025 à 2050 | `https://hrenaud.github.io/calendriers-ics/saisons.ics` |

## Générer les fichiers

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python generer.py
.venv/bin/python -m unittest discover -s tests -t .
```

Les fichiers de `docs/` sont versionnés et publiés tels quels depuis la branche `main`.

## Ajouter un calendrier

1. Créer un module dans `calendriers/`, sur le modèle de `saisons.py` : `FICHIER`, `NOM`, `DESCRIPTION` et `evenements()`.
2. L'ajouter à la liste `CALENDRIERS` de `generer.py`.
3. Lancer `generer.py`, puis ajouter le calendrier à `docs/index.html` et à ce README.

L'`uid` d'un événement doit rester stable, sinon les abonnés verront des doublons.
