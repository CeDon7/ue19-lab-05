import requests
from datetime import datetime

try:
# Récupération top 5 articles
    reponse=requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=10)
    reponse.raise_for_status()
    donnees=reponse.json()
    donne_top5=donnees[:5]

# Récupération de chaque article

    print(f"Top 5 des articles du site Hacker News :")
    for num, i in enumerate(donne_top5, start=1):
        url=f"https://hacker-news.firebaseio.com/v0/item/{i}.json"
        reponse_article=requests.get(url, timeout=10)
        reponse_article.raise_for_status()
        article=reponse_article.json()

        # Afficher by time et url (convertir time)
        date=datetime.fromtimestamp(article.get("time")).strftime("%d/%m/%Y %H:%M")
        auteur,url,titre=article.get("by"),article.get("url","(pas de lien)"),article.get("title")
        
        print(f"{num}. Titre : {titre}\nLe {date} par {auteur}\nLien : {url}")

# Si pas de connexion, timeout ou erreur HTTP :
except requests.exceptions.ConnectionError:
    print("Pas de connexion Internet.")
except requests.exceptions.Timeout:
    print("Le serveur a mit trop de temps à répondre.")
except requests.exceptions.HTTPError:
    print('Erreur HTTP')
