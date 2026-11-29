from django.test import TestCase
from common.tests.factories import accounts_factories as f
from cart.models import Cart



class TestCartModel(TestCase):
    """
    Test cart model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = f.create_test_user()
        
        cls.cart = cls.user.cart

    def test_model_entry(self):
        """
        Test Cart model data insertion/types/field attributes
        """
        data = self.cart
        self.assertTrue(isinstance(data, Cart))
        self.assertEqual(str(data), f"Cart - ({data.user.phone_number.as_national})")
