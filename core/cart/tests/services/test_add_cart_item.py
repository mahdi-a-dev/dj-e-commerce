from django.core.exceptions import ValidationError
from django.test import TestCase
from products.models import Product
from cart.services import add_cart_item
from cart.models import CartItem
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
)



class TestAddCartItemService(TestCase):
    """
    Test add cart item service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        
        cls.cart = cls.user.cart
        
        cls.category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=cls.category
        )
    
    def test_adding_a_item_successful(self):
        """
        Test adding a valid product.
        """
        add_cart_item(self.cart, self.product.pk)
        
        self.cart.refresh_from_db()
        
        self.assertTrue(
            CartItem.objects.filter(
                cart=self.cart,
                product=self.product
            ).exists()
        )
    
    def test_adding_a_out_of_stock_item_failed(self):
        """
        Test adding a out of stock product failed.
        """
        self.product.stock_quantity = 0
        self.product.save(update_fields=["stock_quantity"])
        
        with self.assertRaises(ValidationError):
            add_cart_item(self.cart, self.product.pk)
    
    def test_adding_a_inactive_item_failed(self):
        """
        Test adding a inactive product failed.
        """
        self.product.is_active = False
        self.product.save(update_fields=["is_active"])
        
        with self.assertRaises(ValidationError):
            add_cart_item(self.cart, self.product.pk)
    
    def test_adding_a_unavailable_product_failed(self):
        """
        Test adding a unavailable product failed.
        """
        self.product.delete()
        
        with self.assertRaises(Product.DoesNotExist):
            add_cart_item(self.cart, self.product.pk)
            
    def test_Adding_duplicate_item_does_not_result_in_an_increase_in_quantity(self):
        """
        Test adding a duplicate item does not increase the quantity.
        """
        add_cart_item(self.cart, self.product.pk)
        add_cart_item(self.cart, self.product.pk)
        
        item = CartItem.objects.get(
            cart=self.cart,
            product=self.product    
        )
        
        self.assertEqual(item.quantity, 1)
        