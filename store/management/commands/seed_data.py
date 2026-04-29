from django.core.management.base import BaseCommand
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Seed sample data'

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        Product.objects.all().delete()

        cats = [
            ('Fruits & Vegetables', 'fruits-vegetables', '🥦'),
            ('Dairy & Eggs', 'dairy-eggs', '🥛'),
            ('Meat & Seafood', 'meat-seafood', '🥩'),
            ('Bakery', 'bakery', '🍞'),
            ('Beverages', 'beverages', '🧃'),
            ('Snacks', 'snacks', '🍿'),
        ]
        cat_objs = {}
        for name, slug, icon in cats:
            c = Category.objects.create(name=name, slug=slug, icon=icon)
            cat_objs[slug] = c

        products = [
            ('Organic Broccoli', 'organic-broccoli', 'fruits-vegetables', 'Fresh organic broccoli, hand-picked from local farms. Rich in vitamins C and K.', 2.99, 3.99, 50, True, True, 'https://images.unsplash.com/photo-1459411621453-7b03977f4bfc?w=400'),
            ('Red Apples (1kg)', 'red-apples', 'fruits-vegetables', 'Crisp and sweet red apples. Perfect for snacking or baking. Farm fresh.', 3.49, None, 80, True, False, 'https://images.unsplash.com/photo-1567306226416-28f0efdc88ce?w=400'),
            ('Bananas (bunch)', 'bananas-bunch', 'fruits-vegetables', 'Naturally ripened yellow bananas. Excellent source of potassium.', 1.49, None, 100, False, False, 'https://images.unsplash.com/photo-1481349518771-20055b2a7b24?w=400'),
            ('Cherry Tomatoes', 'cherry-tomatoes', 'fruits-vegetables', 'Sweet and juicy cherry tomatoes. Perfect for salads and pasta.', 3.99, 4.99, 45, True, True, 'https://images.unsplash.com/photo-1546470427-227c5ed0d1b8?w=400'),
            ('Whole Milk (1L)', 'whole-milk', 'dairy-eggs', 'Fresh full-cream whole milk from grass-fed cows. Pasteurized.', 1.99, None, 120, True, False, 'https://images.unsplash.com/photo-1563636619-e9143da7973b?w=400'),
            ('Free Range Eggs (12)', 'free-range-eggs', 'dairy-eggs', 'Dozen large free-range eggs from happy hens. Rich golden yolks.', 4.99, 5.99, 90, True, True, 'https://images.unsplash.com/photo-1569288063643-5d29ad64df09?w=400'),
            ('Greek Yogurt (500g)', 'greek-yogurt', 'dairy-eggs', 'Thick and creamy Greek-style yogurt. High in protein, no added sugar.', 3.49, None, 70, False, False, 'https://images.unsplash.com/photo-1571212515416-fef01fc43637?w=400'),
            ('Cheddar Cheese (400g)', 'cheddar-cheese', 'dairy-eggs', 'Mature cheddar cheese with rich sharp flavour. Great for cooking.', 5.99, 7.49, 55, True, True, 'https://images.unsplash.com/photo-1618164435735-413d3b066c9a?w=400'),
            ('Sourdough Bread', 'sourdough-bread', 'bakery', 'Traditional sourdough loaf with crispy crust. Baked fresh daily.', 4.99, None, 30, True, False, 'https://images.unsplash.com/photo-1600177566059-9a5d9f51c5f3?w=400'),
            ('Croissants (4-pack)', 'croissants', 'bakery', 'Buttery, flaky croissants baked fresh every morning.', 5.49, 6.99, 40, True, True, 'https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400'),
            ('Orange Juice (1L)', 'orange-juice', 'beverages', 'Freshly squeezed 100% orange juice. No added sugar or preservatives.', 3.99, None, 80, True, False, 'https://images.unsplash.com/photo-1621506289937-a8e4df240d0b?w=400'),
            ('Sparkling Water (6pk)', 'sparkling-water', 'beverages', 'Natural sparkling mineral water. Refreshingly crisp.', 4.49, 5.49, 100, False, True, 'https://images.unsplash.com/photo-1560023907-5f339617ea30?w=400'),
            ('Mixed Nuts (200g)', 'mixed-nuts', 'snacks', 'Premium mix of cashews, almonds, walnuts. Lightly salted.', 6.99, 8.99, 65, True, True, 'https://images.unsplash.com/photo-1545769610-f4be5efa5caa?w=400'),
            ('Dark Chocolate (100g)', 'dark-chocolate', 'snacks', '72% cocoa dark chocolate. Rich and smooth. Fairtrade certified.', 2.99, None, 85, False, False, 'https://images.unsplash.com/photo-1606312619070-d48b4c652a52?w=400'),
            ('Chicken Breast (500g)', 'chicken-breast', 'meat-seafood', 'Free-range boneless skinless chicken breast. High protein, low fat.', 7.99, 9.99, 40, True, True, 'https://images.unsplash.com/photo-1604503468506-a8da13d82791?w=400'),
            ('Salmon Fillets (400g)', 'salmon-fillets', 'meat-seafood', 'Fresh Atlantic salmon fillets. Rich in omega-3. Sustainably sourced.', 11.99, None, 25, True, False, 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400'),
        ]

        for name, slug, cat_slug, desc, price, orig_price, stock, featured, on_sale, img in products:
            Product.objects.create(
                name=name, slug=slug, category=cat_objs[cat_slug],
                description=desc, price=price, original_price=orig_price,
                stock=stock, is_featured=featured, is_on_sale=on_sale, image_url=img,
            )
        self.stdout.write(self.style.SUCCESS('Seeded successfully!'))
