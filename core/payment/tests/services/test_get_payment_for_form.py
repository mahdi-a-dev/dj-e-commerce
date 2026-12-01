from django.test import TestCase
from decimal import Decimal
from payment.services import get_payment_for_form
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,
    payment_factories as pf,
)


class TestGetPaymentForFormService(TestCase):
    """
    Test get payment for form service.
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
    
    def test_get_payment(self):
        """
        Test get payemnt successfully.
        """
        payment = get_payment_for_form(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id
        )
        
        self.assertEqual(payment.status, payment.Status.PENDING)
        
        self.assertEqual(payment.amount, Decimal(800))
