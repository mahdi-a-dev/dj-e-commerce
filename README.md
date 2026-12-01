# Django E-Commerce

A Django-based e-commerce platform with product catalog, shopping cart, order management, and payment processing.

## Features

- Products with categories, discounts, and stock tracking
- Shopping cart per user
- Order management with status tracking
- Payment processing with mock provider
- Custom user model authenticated by phone number
- Persian (Farsi) language with `Asia/Tehran` timezone
- Docker Compose support with PostgreSQL

## Tech Stack

- Python 3.14
- Django 6.1.2
- PostgreSQL 17
- `django-phonenumber-field`, `pillow`, `psycopg`, `python-decouple`

## Quick Start

```bash
# 1. Clone and enter the project
cd django-e-commerce

# 2. Copy and configure environment
cp .env.example .env
# Edit .env with your values

# 3. Start with Docker
docker compose up --build

# 4. Run migrations and create superuser
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

App runs at `http://localhost:8000`.

## Without Docker

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

cd core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Project Structure

- `core/accounts` - Users, profiles, addresses
- `core/products` - Products, categories, discounts, images
- `core/cart` - Shopping carts and items
- `core/orders` - Orders and order items
- `core/payment` - Payments with mock provider
- `core/storefront` - Public storefront views
- `core/core/settings` - Dev/prod settings

## Linting

```bash
ruff check .
```

## Environment

See `.env.example` for required variables (`SECRET_KEY`, database credentials, etc.).

No commit was made.