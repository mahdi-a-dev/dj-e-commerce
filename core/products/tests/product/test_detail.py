from django.test import TestCase
from products.models import Product, Category
from django.urls import reverse
from common.tests.factories import products_factories as f
from products.tests.mixins.product_mixin import ActiveProductTestMixin


class ProductDetailTest(ActiveProductTestMixin, TestCase):
    """
    Test ProductDetail view.
        
    Use ActiveProductTestMixin which contains Active product Tests. 
    """
    @classmethod
    def setUpTestData(cls):
        # Initializing Categories and Products
        
        category = f.create_test_category()
        
        # Active product to be displayed
        cls.active_product = f.create_test_product(
            category=category,
            title="Pc"
        )

        # Inactive product that should not be displayed
        cls.inactive_product = f.create_test_product(
            category=category,
            title="Tv",
            is_active=False
        )
        
        # View url
        cls.url = reverse(
            "products:detail",
            kwargs={
                "pk": cls.active_product.pk,
                "slug": cls.active_product.slug
            }
        )
        