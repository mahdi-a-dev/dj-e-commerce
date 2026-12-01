from django.test import TestCase
from decimal import Decimal
from payment.models import Payment
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,
    payment_factories as pf,
)


class TestPaymentModel(TestCase):
    """
    Test payment model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
                
        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address,
        )
        
        cls.payment = pf.create_test_payment(
            order=cls.order
        )
        
    def test_model_entry(self):
        """
        Test Payment model data insertion/types/field attributes
        """
        data = self.payment
        self.assertTrue(isinstance(data, Payment))
        self.assertEqual(str(data), f"Payment-{data.id}")
        
        self.assertEqual(data.amount, Decimal(800))