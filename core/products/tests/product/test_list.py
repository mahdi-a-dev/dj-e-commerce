from django.test import TestCase
from django.urls import reverse
from decimal import Decimal
from common.tests.factories import products_factories as f
from products.tests.mixins.product_mixin import ProductListTestMixin


class ProductListTests(ProductListTestMixin, TestCase):
    """
    Test ProductList view.
    
    Use ProductListMixin which contains 
    Active product, Pagination and Ordering Tests.
    
    """
    @classmethod
    def setUpTestData(cls):
        # Initializing Categories and Products

        cls.category = f.create_test_category()
        
        # Active product to be displayed
        cls.active_product = f.create_test_product(
            category=cls.category,
            title="Pc"
        )

        # Inactive product that should not be displayed
        cls.inactive_product = f.create_test_product(
            category=cls.category,
            title="Tv",
            is_active=False
        )
        
        # View url
        cls.url = reverse("products:list")
        
       # Another active product for use in product sorting
        f.create_test_product(
            category=cls.category,
            title="Game",
            price=Decimal(2000)    
        )
        
        
         
        

        