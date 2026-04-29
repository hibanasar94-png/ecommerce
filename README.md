# 🛒 FreshMart — Django Supermarket App

A full-featured supermarket web application built with Python Django.

## Features
- 🏠 Beautiful homepage with hero section, featured products, and categories
- 🛍️ Product catalog with search, filter by category
- 📦 Product detail pages with related products
- 🛒 Shopping cart (add, update quantity, remove)
- 💳 Checkout with order placement
- ✅ Order confirmation page
- 🔧 Django admin panel for management
- 📱 Responsive design

## Setup & Run

```bash
# 1. Install dependencies
pip install django pillow

# 2. Apply migrations
python manage.py migrate

# 3. Seed sample data (16 products, 6 categories)
python manage.py seed_data

# 4. Create admin user
python manage.py createsuperuser

# 5. Run the server
python manage.py runserver
```

## Access
- 🌐 **App**: http://127.0.0.1:8000/
- 🔧 **Admin**: http://127.0.0.1:8000/admin/
  - Username: `admin` | Password: `admin123`

## Tech Stack
- Python 3 + Django
- SQLite database
- HTML5 + CSS3 (no frameworks, pure custom CSS)
- Google Fonts (Playfair Display + DM Sans)
