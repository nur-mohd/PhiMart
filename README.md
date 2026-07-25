# PhiMart

PhiMart is a Django REST Framework e-commerce backend for managing products, categories, reviews, carts, and orders. It uses JWT authentication, Djoser user endpoints, nested routes for cart and product resources, and Swagger/ReDoc for API documentation.

## Features

- Product and category management
- Product reviews and product image endpoints
- Cart and cart item APIs with nested routing
- Order creation, cancellation, and admin status updates
- JWT authentication with Djoser
- Swagger and ReDoc API documentation
- SQLite database for local development

## Tech Stack
- Python
- Django
- Django REST Framework
- Djoser
- Simple JWT
- django-filter
- drf-yasg
- django-debug-toolbar

## Project Structure

- `phi_mart/` - Django project configuration and root URLs
- `api/` - API router and root endpoints
- `product/` - Product, category, review, and image logic
- `order/` - Cart, cart item, and order logic
- `users/` - Custom user model, serializers, and auth helpers
- `fixtures/` - Sample JSON data
- `media/` - Uploaded product images

## Requirements

- Python
- pip
- A virtual environment is recommended for local development

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Create a superuser:

```bash
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

## API Endpoints

- Root API: `/`
- API v1: `/api/v1/`
- Auth: `/api/v1/auth/`
- Swagger UI: `/swagger/`
- ReDoc: `/redoc/`
- Admin: `/admin/`

## Main Resources

- `products/`
- `categories/`
- `carts/`
- `orders/`
- Nested routes for `reviews/`, `images/`, and cart `items/`

## Product API Behavior

- Products can be listed, searched, filtered, and ordered.
- Categories expose a product count.
- Reviews are tied to a product and a user.
- Product images are nested under a product.
- Carts expose cart items and total price.
- Orders support creation, cancellation, and admin status updates.

## Authentication

The API uses JWT authentication. After creating a user, obtain a token through the Djoser JWT endpoints and send it in the `Authorization` header using the `JWT` prefix.

## Sample Data

A sample product fixture is available at `fixtures/product_data.json`.

## Notes

- The project currently uses SQLite for local development.
- Uploaded media is stored under `media/` and served in development.
- Debug toolbar is enabled for local debugging.
