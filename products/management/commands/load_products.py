import csv
import os
from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Load products from products_data.csv into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            default='products_data.csv',
            help='Path to the CSV file (default: products_data.csv)'
        )

    def handle(self, *args, **options):
        filepath = options['file']

        if not os.path.exists(filepath):
            self.stderr.write(self.style.ERROR(f'File not found: {filepath}'))
            return

        self.stdout.write(f'Loading products from {filepath}...')

        # Clear existing products to avoid duplicates
        Product.objects.all().delete()
        self.stdout.write('Cleared existing products.')

        count = 0
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            products_to_create = []

            for row in reader:
                
                tags_raw = row.get('tags', '')
                tags_list = [t.strip() for t in tags_raw.split(',') if t.strip()]

                products_to_create.append(Product(
                    product_name=row['product_name'],
                    product_description=row.get('product_description', ''),
                    category=row['category'],
                    tags=tags_list,
                ))
                count += 1

        # bulk_create inserts all at once — much faster than individual saves
        Product.objects.bulk_create(products_to_create)
        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {count} products.'))