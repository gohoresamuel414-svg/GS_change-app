# Image légère Python pour exécuter l'application Flask
FROM python:3.11-slim

# Répertoire de travail
WORKDIR /app

# Variables d'environnement pour un container propre
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copier et installer les dépendances
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copier le reste de l'application
COPY . ./

# Exposer le port Flask
EXPOSE 5000

# Commande par défaut
CMD ["python", "app.py"]
