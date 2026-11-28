from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from orders.services import get_user_cart

User = get_user_model()


class TestGetCartService(TestCase):
    """
    Test get user cart service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            phone_number="09101112233",
            password="test-123"
        )
        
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