from django.core.management.base import BaseCommand
from store.models import Product

DATA = [
    ('Cotton Kurta', 'Soft breathable cotton kurta, perfect for daily wear.', 799, 25),
    ('Wireless Earbuds', 'Bluetooth 5.3, 24-hour battery with charging case.', 1999, 40),
    ('Steel Water Bottle', 'Insulated 750 ml bottle. Keeps drinks cold for 24 hours.', 549, 60),
    ('Leather Wallet', 'Slim bifold wallet with six card slots.', 649, 30),
    ('Desk Lamp', 'LED lamp with three brightness levels and USB charging.', 1299, 15),
    ('Running Shoes', 'Lightweight shoes with cushioned sole for long runs.', 2499, 20),
    ('Backpack 30L', 'Water-resistant laptop backpack with padded straps.', 1499, 35),
    ('Ceramic Mug Set', 'Set of 4 handmade mugs, dishwasher safe.', 899, 18),
]


class Command(BaseCommand):
    help = 'Add sample products'

    def handle(self, *a, **kw):
        for name, desc, price, stock in DATA:
            Product.objects.get_or_create(name=name, defaults={
                'description': desc, 'price': price, 'stock': stock,
                'image_url': f"https://picsum.photos/seed/{name.replace(' ', '')}/600/450"})
        self.stdout.write(self.style.SUCCESS('Sample products added.'))
