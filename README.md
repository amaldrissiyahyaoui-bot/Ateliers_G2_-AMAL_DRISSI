# SimpliCulinary - Projet Django

Projet e-commerce culinaire réalisé selon les Ateliers 1 à 5.

## Structure du projet

```
SimpliCulinary/
├── backend/          # Configuration Django (settings, urls)
├── base/             # App centrale (page d'accueil, template de base)
├── products/         # Catalogue produits (modèles, vues génériques, admin)
├── cart/             # Gestion du panier (session + utilisateur connecté)
├── orders/           # Gestion des commandes
├── users/            # Authentification (CustomUser, inscription, connexion)
├── templates/        # Templates HTML Bootstrap 5
├── static/           # Fichiers statiques
├── media/            # Images uploadées
└── manage.py
```

## Lancer le projet

```bash
# 1. Créer et activer l'environnement virtuel
python -m venv venv
source venv/bin/activate   # Linux/Mac
# ou
venv\Scripts\activate      # Windows

# 2. Installer les dépendances
pip install django pillow faker django-crispy-forms crispy-bootstrap5

# Pour MySQL (optionnel) :
pip install mysqlclient

# 3. Appliquer les migrations
python manage.py migrate

# 4. Générer des données fictives
python manage.py fake_data

# 5. Créer un super utilisateur
python manage.py createsuperuser

# 6. Lancer le serveur
python manage.py runserver
```

## Accès

- **Site** : http://127.0.0.1:8000/
- **Admin** : http://127.0.0.1:8000/admin/
  - Utilisateur : `admin` / Mot de passe : `admin1234`
- **Produits** : http://127.0.0.1:8000/products/
- **Panier** : http://127.0.0.1:8000/cart/
- **Inscription** : http://127.0.0.1:8000/users/signup/

## MySQL (Atelier 3)

Dans `backend/settings.py`, décommenter la section MySQL et configurer :
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'dbculinary',
        'USER': 'root',
        'PASSWORD': 'admin',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

## Fonctionnalités implementées

- **Atelier 1** : Projet Django, environnement virtuel, 5 applications
- **Atelier 2** : Vues (View), URLs, Templates
- **Atelier 3** : Modèles (Product, Category, CustomUser, Cart, CartItem, Order, OrderItem), MySQL, Faker
- **Atelier 4** : Template de base Bootstrap 5, navbar, FontAwesome, héritage de templates
- **Atelier 5** : Vues génériques (ListView, DetailView, DeleteView, CreateView), formulaires Django, Crispy Forms, gestion du panier, inscription/connexion, processus de commande
