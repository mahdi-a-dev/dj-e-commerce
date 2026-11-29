from django.test import TestCase
from django.urls import reverse
from common.tests.factories import products_factories as f
from decimal import Decimal
from products.tests.mixins.product_mixin import ProductListTestMixin


class CategoryListTests(ProductListTestMixin, TestCase):
    """
    Test CategoryList view.
    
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
       
       # Another active product for use in product sorting
        f.create_test_product(
            category=cls.category,
            title="Game",
            price=Decimal(2000)    
        )
        
        # View url
        cls.url = reverse(
            "products:category-list",
            kwargs={
                "slug": cls.category.slug
            }
        )

        # another category
        category = f.create_test_category(
            name="other category",
            slug="other-category"
        )
        
        # product with this category
        cls.product = f.create_test_product(
            category=category
        )
        
    
    def test_filters_products_by_category(self):
        """
        Category list shows only products fron requested category.
        """
        response = self.client.get(
            self.url,
        )
                
        self.assertNotContains(response, self.product)
        
        