from decimal import Decimal

from common.tests.factories import accounts_factories as af
from common.tests.factories import order_factories as of
from django.test import TestCase

from orders.models import Order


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
            address=cls.address,
        )

    def test_model_entry(self):
        """
        Test Order model data insertion/types/field attributes
        """
        data = self.order
        self.assertTrue(isinstance(data, Order))
        self.assertEqual(str(data), f"ORDER-{data.id}")

        self.assertEqual(data.total, Decimal(800))
