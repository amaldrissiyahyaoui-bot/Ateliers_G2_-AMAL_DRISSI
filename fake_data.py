from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category, Product
import random


class Command(BaseCommand):
    help = 'Génère les données fictives pour les produits'

    def handle(self, *args, **options):
        faker = Faker('fr_FR')

        # Créer 5 catégories
        categories = []
        culinary_categories = ['Scelleurs sous vide', 'Accessoires', 'Précision Cooker', 'Ustensiles', 'Électroménager']
        for cat_name in culinary_categories:
            slug = faker.slug()
            categorie, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': slug}
            )
            categories.append(categorie)
            if created:
                self.stdout.write(f'Catégorie créée avec succès: {cat_name}')

        # Créer des produits
        product_names = [
            'Machine à emballer sous vide Pro',
            'Mini cuiseur de précision',
            'Récipient isotherme pour cuiseur',
            'Poêle en fonte',
            'Couteau de chef professionnel',
            'Balance de cuisine numérique',
            'Thermomètre de cuisson',
            'Robot de cuisine multifonction',
        ]
        for i, name in enumerate(product_names):
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'description': faker.text(max_nb_chars=450),
                    'price': round(random.uniform(100, 3000), 2),
                    'stock': random.randint(0, 100),
                    'category': random.choice(categories),
                }
            )
            if created:
                self.stdout.write(f'Produit {i+1} créé avec succès: {name}')
