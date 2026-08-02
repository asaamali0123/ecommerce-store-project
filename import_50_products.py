import os
import django
import requests
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product

def import_fresh_data():
    # 1. DELETE EVERYTHING FIRST (This removes the "General" items)
    print("Deleting old products...")
    Product.objects.all().delete()

    # 2. Fetch 50 products from DummyJSON
    print("Fetching new products from API...")
    url = 'https://dummyjson.com/products?limit=50'
    response = requests.get(url)
    data = response.json()['products']

    for item in data:
        print(f"Adding: {item['title']} | Category: {item['category']}")
        
        # 3. Save with the real category from the API
        p = Product(
            name=item['title'],
            price=item['price'],
            description=item['description'],
            category=item['category'] # This is the important line
        )
        
        # Save image
        img_res = requests.get(item['thumbnail'])
        if img_res.status_code == 200:
            p.image.save(f"{item['id']}.jpg", ContentFile(img_res.content), save=True)

    print("Success! Your store is now categorized.")

if __name__ == '__main__':
    import_fresh_data()