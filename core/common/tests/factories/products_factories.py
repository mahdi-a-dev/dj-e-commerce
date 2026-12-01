from decimal import Decimal

from products.models import Category, Product


def create_test_category(**kwargs):
    """
    Create an category with consistent default data.
    """
    defaults = {"name": "tech", "slug": "tech"}
    defaults.update(kwargs)

    return Category.objects.create(**defaults)


def create_test_product(category, **kwargs):
    """
    Create an product with consistent default data.
    """
    defaults = {
        "category": category,
        "title": "product 1",
        "slug": "product-1",
        "discount": None,
        "price": Decimal(1000),
        "main_image": "product-image.jpg",
        "stock_quantity": 1,
        "is_active": True,
    }
    defaults.update(kwargs)

    return Product.objects.create(**defaults)


def create_test_products(category, stock_quantity, number_of_product):
    """
    Create products with a specified given number.
    """
    return Product.objects.bulk_create(
        [
            Product(
                category=category,
                title=f"product {i}",
                slug=f"product-{i}",
                discount=None,
                price=Decimal(150) * i,
                main_image="product-image.jpg",
                stock_quantity=stock_quantity,
            )
            for i in range(1, number_of_product + 1)
        ]
    )
