# ShopZone – Simple E-commerce Store (Django)

## Setup
```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed             # sample products
python manage.py createsuperuser  # admin account (optional)
python manage.py runserver
```
Open http://127.0.0.1:8000/  (admin panel: /admin/)

## Features
- Product listing + search, product details page
- Session-based shopping cart (add / update / remove)
- Register / login / logout
- Checkout and order processing (stock reduces, order history)
- SQLite database: Products, Users, Orders, OrderItems
