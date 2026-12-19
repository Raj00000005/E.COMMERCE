ShopZone – Django E-commerce Web Application
ShopZone is a simple e-commerce web application developed using Python and Django. It allows users to browse products, search the catalogue, manage a shopping cart, create an account, and place orders. It also includes a Django administration panel for managing products and orders.
Features
- Product catalogue: Browse available products and view individual product details.
- Product search: Search products by name.
- Shopping cart: Add products, update quantities, and remove items from the cart.
- User authentication: Register, log in, and log out.
- Checkout: Submit customer details and place an order (login required).
- Order management: View order history and individual order details.
- Stock management: Product stock is reduced when an order is placed.
- Admin panel: Manage products and orders through Django Admin.
- Sample data: Populate the catalogue with sample products using a custom management command.
Technology Stack
Technology	Purpose
Python	Backend programming language
Django	Web framework
HTML	Page structure
CSS	Styling
JavaScript	Client-side interactions
SQLite	Database (default configuration)
Django Template Engine	Dynamic page rendering
Project Structure
shopzone/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── store/
│   ├── management/
│   │   └── commands/
│   │       └── seed.py
│   ├── migrations/
│   ├── static/
│   │   └── store/
│   │       ├── app.js
│   │       └── style.css
│   ├── templates/
│   │   └── store/
│   │       ├── base.html
│   │       ├── product_list.html
│   │       ├── product_detail.html
│   │       ├── cart.html
│   │       ├── checkout.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── order_list.html
│   │       └── order_detail.html
│   ├── admin.py
│   ├── cart.py
│   ├── context.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
└── README.md
Installation and Setup
Follow these steps to run ShopZone on your local computer.
1. Clone the Repository
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd shopzone
Replace the repository URL with your actual GitHub repository URL.
2. Create a Virtual Environment
python -m venv venv
3. Activate the Virtual Environment
Windows (Command Prompt / PowerShell):
venv\Scripts\activate
Git Bash:
source venv/Scripts/activate
Linux / macOS:
source venv/bin/activate
4. Install Dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
5. Apply Database Migrations
python manage.py migrate
6. Add Sample Products
python manage.py seed
This command adds sample products to the database. Existing products with the same names are not duplicated.
7. Create an Admin Account (Optional)
python manage.py createsuperuser
Follow the prompts to create your administrator account.
8. Run the Development Server
python manage.py runserver
Open the application in your browser:
- ShopZone: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/
Main Application Pages
Page	URL
Product listing	/
Product details	/product/<product_id>/
Shopping cart	/cart/
Checkout	/checkout/
Register	/register/
Login	/login/
Order history	/orders/
Admin panel	/admin/
Database Models
The application includes three main models:
- Product: Stores product name, description, price, image URL, available stock, and creation date.
- Order: Stores customer details, order total, order status, and creation date.
- OrderItem: Stores the products, prices, and quantities associated with an order.
SQLite is configured as the default database.
How to Use
1. Open the ShopZone home page.
2. Browse the available products or search by product name.
3. Open a product to view its details.
4. Add products to your shopping cart.
5. Update quantities or remove items from the cart.
6. Register or log in to continue to checkout.
7. Enter your delivery details and place the order.
8. View your order information from the order history page.
Administrators can log in through /admin/ to manage products and orders.
Notes
- Checkout requires the user to be logged in.
- The shopping cart uses Django sessions.
- Product stock is checked before an order is placed and reduced after successful order creation.
- The project uses SQLite by default.
- The repository code does not show an integrated online payment gateway; checkout creates an order without processing an online payment.
Production Security
This repository is configured for local development. Before deploying it publicly:
- Set DEBUG = False.
- Replace the development SECRET_KEY with a secure environment-based value. Do not commit secrets to GitHub.
- Configure ALLOWED_HOSTS for your deployment domain.
- Review Django's deployment checklist: https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
- Configure production static-file serving and a suitable production database.
