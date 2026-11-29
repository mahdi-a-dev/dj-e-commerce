from django.core.exceptions import ValidationError
from django.test import TestCase
from orders.services import update_product_stock
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf
)


class TestUpdateProductStockService(TestCase):
    """
    Test update product stock service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
                
        cls.cart = cls.user.cart
        
        cls.address = af.create_test_address(cls.user)
        
        category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=category,
            stock_quantity=5
        )
        
        cls.cart_item = cf.create_test_cart_item(
            cart=cls.cart,
            product=cls.product,
            quantity=3
        )
    
    def test_updating_product_stock(self):
        """
        Test update product stock.
        """
        update_product_stock(self.cart)
        
        self.product.refresh_from_db()
        
        self.assertEqual(
            self.product.stock_quantity,
            2
        )
    
    def test_update_when_product_is_out_of_stock(self):
        """
        Test update when product is out of stock.
        """
        
        # Set product quantity to 0
        self.product.stock_quantity = 0
        self.product.save(update_fields=["stock_quantity"])
        
        with self.assertRaises(ValidationError):
            update_product_stock(self.cart)
    
    def test_update_when_product_stock_is_insufficient(self):
        """
        Test update when product stock is insufficient.
        """
        
        # Set item quantity to an amount greater than the stock level
        self.cart_item.quantity = 6
        self.cart_item.save(update_fields=["quantity"])
        
        with self.assertRaises(ValidationError):
            update_product_stock(self.cart)