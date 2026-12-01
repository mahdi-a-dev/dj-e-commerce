from django.test import TestCase
from decimal import Decimal
from django.utils import timezone
from datetime import timedelta
from payment.services import get_user_order
from django.core.exceptions import ValidationError
from orders.models import Order
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,
)


class TestGetUserOrderService(TestCase):
    """
    Test get user order service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
                
        cls.address = af.create_test_address(cls.user)
        
        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address,
        )
    
    def test_get_order(self):
        """
        Test get order successfully.
        """
        order = get_user_order(
            user=self.user,
            order_key=self.order.order_key
        )
        self.assertEqual(order.status, Order.Status.PENDING_PAYMENT)
        
        self.assertEqual(order.subtotal, Decimal(1000))
        self.assertEqual(order.discount_amount, Decimal(200))
        self.assertEqual(order.total, Decimal(800))
             
    def test_get_order_when_status_is_not_pending_payment(self):
        """
        Test get order when status is not pending-payment.
        """
        self.order.status = Order.Status.PROCESSING
        self.order.save(update_fields=["status"])
        
        with self.assertRaises(ValidationError):
            get_user_order(
                user=self.user,
                order_key=self.order.order_key
            )

    def test_get_order_when_order_is_expired(self):
        """
        Test get order when order is expired.
        """
        self.order.expired = timezone.now() - timedelta(seconds=5)
        self.order.save(update_fields=["expired"])
        
        with self.assertRaises(ValidationError):
            get_user_order(
                user=self.user,
                order_key=self.order.order_key
            )