# Hacker News Top 5 articles - ue19-lab-05

Ce programme affiche les 5 articles les plus populaires du site Hacker News, avec leur auteur, leur date de publication et un lien vers chaque article.

## Fonctionnalités

- Récupère en direct le top 5 de Hacker News via son API publique (sans clé ni authentification)
- Affiche pour chaque article : le titre, l'auteur, la date de publication et le lien
- Affiche « (pas de lien) » pour les posts sans URL externe (ex. « Ask HN »)
- Gère les erreurs avec un message clair : pas de connexion Internet, serveur trop lent (timeout), erreur HTTP

## Prérequis

- **Python 3** (chemin A) **ou** **Docker** (chemin B)
- Une connexion Internet

## Installation et lancement

Copier le projet :

```bash
git clone https://github.com/CeDon7/ue19-lab-05.git
cd ue19-lab-05
```

### Chemin A : avec Python

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux / macOS
pip install -r requirements.txt
python app.py
```

### Chemin B : avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Exemple de sortie

```
Top 5 des articles du site Hacker News :
1. Titre : Materia-UI: A Final Fantasy VII UI component library
Le 07/12/2026 15:32 par harmoni-pet
Lien : https://www.materia-ui.com/
2. Titre : RCE Exploit in TeamViewer
Le 07/12/2026 12:35 par gaybees
Lien : https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/
3. Titre : Exit Signs: A Deep Dive into the Backhaul Infrastructure of Residential Proxies
Le 07/12/2026 17:26 par bathory
Lien : https://arxiv.org/abs/2612.07426
4. Titre : Lawmakers Probe Data Security at ID Verification Firms
Le 07/12/2026 16:19 par Bender
Lien : https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/
5. Titre : Little Snitch 7 is available
Le 07/12/2026 17:35 par gilmead
Lien : https://www.obdev.at/products/littlesnitch/index.html
```

## API utilisée

| Endpoint | Rôle |
|---|---|
| `https://hacker-news.firebaseio.com/v0/topstories.json` | Liste des IDs des articles les plus populaires |
| `https://hacker-news.firebaseio.com/v0/item/<id>.json` | Détails d'un article (titre, auteur, date, lien…) |