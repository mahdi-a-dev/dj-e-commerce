from django.test import TestCase
from datetime import timedelta
from orders.models import Order
from django.utils import timezone
from payment.models import Payment
from payment.services import complete_payment
from django.core.exceptions import ValidationError
from payment.providers.mock.mock_provider import mock_provider
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,
    payment_factories as pf,
)


class TestCompletePaymentService(TestCase):
    """
    Test complete payment service.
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
    
    def test_complete_payment_successfully(self):
        """
        Test complete payment successfully.
        """
        status = mock_provider.process("success")
        
        complete_payment(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id,
            provider_status=status
        )

        self.payment.refresh_from_db()
        
        self.assertEqual(self.payment.status, Payment.Status.SUCCESS)
    
    def test_complete_payment_failed(self):
        """
        Test complete payment failed.
        """
        status = mock_provider.process("failed")
        
        complete_payment(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id,
            provider_status=status
        )

        self.payment.refresh_from_db()
        
        self.assertEqual(self.payment.status, Payment.Status.FAILED)
        
    def test_complete_payment_when_no_payment_exists(self):
        """
        Test complete paymant when no payment exists.
        """
        self.payment.delete()

        with self.assertRaises(ValidationError):
            complete_payment(
                user=self.user,
                order_key=self.order.order_key,
                payment_id=self.payment.id,
                provider_status="success"
            )

    def test_complete_payment_when_payment_status_is_not_pending(self):
        """
        Test complete payment when payment status is not pending.
        """        
        self.payment.status = Payment.Status.SUCCESS
        self.payment.save(update_fields=["status"])

        with self.assertRaises(ValidationError):
            complete_payment(
                user=self.user,
                order_key=self.order.order_key,
                payment_id=self.payment.id,
                provider_status="success"
            )
    
    def test_complete_payment_when_status_is_not_valid(self):
        """
        Test complete payment when status is not valid.
        """        
        with self.assertRaises(ValidationError):
            complete_payment(
                user=self.user,
                order_key=self.order.order_key,
                payment_id=self.payment.id,
                provider_status="canceled"
            )
    
    def test_complete_payment_when_order_is_expired(self):
        """
        Test complete payment when order is expired.
        """
        self.order.expired = timezone.now() - timedelta(seconds=1)
        self.order.save(update_fields=["expired"])
                
        complete_payment(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id,
            provider_status="success"
        )
        
        self.payment.refresh_from_db()
        
        self.assertEqual(self.payment.status, Payment.Status.CANCELED)

    def test_complete_payment_when_payment_is_expired(self):
        """
        Test complete payment when payment is expired.
        """
        self.payment.expired = timezone.now() - timedelta(seconds=1)
        self.payment.save(update_fields=["expired"])
                
        complete_payment(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id,
            provider_status="success"
        )
        
        self.payment.refresh_from_db()
        
        self.assertEqual(self.payment.status, Payment.Status.CANCELED)
    
    def test_complete_payment_when_order_status_is_not_pending_payment(self):
        """
        Test complete payment when payment is expired.
        """
        self.order.status = Order.Status.PROCESSING
        self.order.save(update_fields=["status"])
                
        complete_payment(
            user=self.user,
            order_key=self.order.order_key,
            payment_id=self.payment.id,
            provider_status="success"
        )
        
        self.payment.refresh_from_db()
        
        self.assertEqual(self.payment.status, Payment.Status.CANCELED)
    