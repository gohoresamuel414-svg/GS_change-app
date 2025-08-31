from app import app

# Fichier WSGI simple pour Gunicorn / PaaS
# Expose l'objet `app` utilisé par gunicorn: `gunicorn wsgi:app`

if __name__ == '__main__':
    app.run()
