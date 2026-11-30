from django.core.exceptions import ValidationError
from django.test import TestCase
from orders.services import validate_cart
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf
)


class TestValidateCartService(TestCase):
    """
    Test validate cart service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        
        cls.cart = cls.user.cart
        
        cls.address = af.create_test_address(cls.user)
        
        category = pf.create_test_category()
        
        cls.product = pf.create_test_product(category)
        
        cls.cart_item = cf.create_test_cart_item(
            cart=cls.cart,
            product=cls.product
        )
    
    def test_cart_is_empty(self):
        """
        Test validate user cart when cart is empty.
        """
        self.cart_item.delete()

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
    
    def test_address_does_not_belong_to_user(self):
        """
        Test validate cart when address does not belong to user.
        """
        another_user = af.create_test_user(
            phone_number="09190000000"
        )
        
        cf.create_test_cart_item(
            cart=another_user.cart,
            product=self.product
        )
                
        with self.assertRaises(ValidationError):
            validate_cart(
                user=another_user,
                cart=another_user.cart,
                address=self.address
            )
    
    def test_cart_does_not_belong_to_user(self):
        """
        Test validate cart when user is not owner.
        """
        another_user = af.create_test_user(
            phone_number="09190000000"
        )
        
        cf.create_test_cart_item(
            cart=another_user.cart,
            product=self.product
        )
        
        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=another_user.cart,
                address=self.address
            )
    
    def test_product_is_inactive(self):
        """
        Test validate cart when product is inactive.
        """
        
        # Set product status to inactive
        self.product.is_active = False
        self.product.save(update_fields=["is_active"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
            
    def test_product_is_not_of_stock(self):
        """
        Test validate cart when product is out of stock.
        """
        
        # Set product quantity to 0
        self.product.stock_quantity = 0
        self.product.save(update_fields=["stock_quantity"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
    
    def test_product_stock_is_insufficient(self):
        """
        Test validate cart when product stock is insufficient.
        """
        
        # Set the product quantity to an amount greater than the stock level
        self.cart_item.quantity = 6
        self.cart_item.save(update_fields=["quantity"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )