from django.test import TestCase
from decimal import Decimal
from orders.models import Order
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of
)


class TestOrderModel(TestCase):
    """
    Test order model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
                
        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(
            user=cls.user,
            profile=cls.user.profile,
            address=cls.address,
            total=Decimal(800)
        )
        
    def test_model_entry(self):
        """
        Test Order model data insertion/types/field attributes
        """
        data = self.order
        self.assertTrue(isinstance(data, Order))
        self.assertEqual(str(data), f"ORDER-{data.id}")
        
        self.assertEqual(data.total, Decimal(800))