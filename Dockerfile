FROM python:3.13-slim

# Appliquer les correctifs de sécurité Debian (openssl, zstd…)
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
# Installer les dépendances, puis supprimer pip : inutile à l'exécution
RUN pip install --no-cache-dir -r requirements.txt && pip uninstall -y pip

COPY app.py .

CMD ["python", "app.py"]