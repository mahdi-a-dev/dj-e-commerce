from django.core.exceptions import ValidationError
from django.test import TestCase
from common.tests.factories import accounts_factories as f
from orders.services import get_user_cart


class TestGetCartService(TestCase):
    """
    Test get user cart service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = f.create_test_user()
        
        cls.cart = cls.user.cart
    
    def test_get_user_cart(self):
        """
        Test get user cart when user have a cart.
        """
        cart = get_user_cart(self.user)
        
        self.assertEqual(cart, self.cart)
    
    def test_user_have_no_cart(self):
        """
        Test get user cart when user don't have a cart.
        """
        self.cart.delete()
        
        self.user.refresh_from_db()
        
        with self.assertRaises(ValidationError):
            get_user_cart(self.user)