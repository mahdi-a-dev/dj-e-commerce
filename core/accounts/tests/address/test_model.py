from django.test import TestCase
from common.tests.factories import accounts_factories as f
from accounts.models import Address


class TestAddressModel(TestCase):
    """
    Test address model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = f.create_test_user()

        cls.address = f.create_test_address(cls.user)
    
    def test_address_model_entry(self):
        """
        Test address model data insertion/types/field attributes
        """
        data = self.address
        self.assertTrue(isinstance(data, Address))

        self.assertEqual(str(data), data.title)
    
        