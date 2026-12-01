from decimal import Decimal

from common.tests.factories import (
    accounts_factories as af,
)
from common.tests.factories import (
    order_factories as of,
)
from common.tests.factories import (
    payment_factories as pf,
)
from django.core.exceptions import ValidationError
from django.test import TestCase

from payment.models import Payment
from payment.services import initiate_payment


class TestInitiatePaymentService(TestCase):
    """
    Test initiate payment service.
    """

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()

        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address,
        )

    def test_initiate_payment(self):
        """
        Test initiate payment successfully.
        """
        payment = initiate_payment(user=self.user, order_key=self.order.order_key)

        self.assertEqual(payment.order, self.order)
        self.assertEqual(payment.status, payment.Status.PENDING)
        self.assertEqual(payment.amount, Decimal(800))

    def test_initiate_when_successful_payment_exists(self):
        """
        Test initiate payment when a successful payment exists.
        """
        pf.create_test_payment(order=self.order, status=Payment.Status.SUCCESS)

        with self.assertRaises(ValidationError):
            initiate_payment(user=self.user, order_key=self.order.order_key)

    def test_initiate_when_pending_payment_exists(self):
        """
        Test initiate payment when a pending payment exists.
        """
        payment = pf.create_test_payment(
            order=self.order,
            amount=Decimal(1000),
        )

        returned_payment = initiate_payment(
            user=self.user,
            order_key=self.order.order_key,
        )

        self.assertEqual(payment, returned_payment)
        self.assertEqual(returned_payment.amount, Decimal(1000))
