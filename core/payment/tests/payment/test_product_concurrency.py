from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from payment.models import Payment
from orders.models import Order
from payment.services import initiate_payment, complete_payment

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TransactionTestCase
from django.db import close_old_connections

from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,
    payment_factories as pf
)

User = get_user_model()


class PaymentConcurrencyTest(TransactionTestCase):
    """
    Test payment concurrency.
    """
    def setUp(self):
        self.user = af.create_test_user()
        
        self.address = af.create_test_address(self.user)
        
        self.order = of.create_test_order(
            user=self.user,
            address=self.address
        )
        
    def test_concurrent_initiate_payment_creates_only_one_payment(self):
        """
        Test initiate_payment method create only one payment.
        """
        
        # Set the barrier for two thread
        barrier = Barrier(2, timeout=10)
        
        def initiate():
            # Close old database connections before start
            close_old_connections()
            
            try:
                user = User.objects.get(pk=self.user.pk)
                
                barrier.wait()
                
                payment = initiate_payment(
                    user=user,
                    order_key=self.order.order_key
                )
                
                return payment.pk
            
            finally:
                # Close old database connections After
                close_old_connections()
        
        # Executor with two Thread
        with ThreadPoolExecutor(max_workers=2) as executor:
            futures = [
                executor.submit(initiate),
                executor.submit(initiate)
            ]
            
            payment_ids = [
                future.result()
                for future in futures
            ]
        
        self.assertEqual(payment_ids[0], payment_ids[1])
        
        self.assertEqual(
            Payment.objects.filter(
                order=self.order
                ).count(),
            1
        )
    
    def test_concurrent_complete_payment_processes_only_once(self):
        """
        Test complete payment process only once.
        """
        payment = pf.create_test_payment(
            order=self.order
        )
        
        # Set the barrier for two thread
        barrier = Barrier(2, timeout=10)
        
        def complete():
            # Close old database connections before start
            close_old_connections()
            
            try:
                user = User.objects.get(pk=self.user.pk)
                
                barrier.wait()
                
                try:
                    complete_payment(
                        user=user,
                        order_key=self.order.order_key,
                        payment_id=payment.id,
                        provider_status=Payment.Status.SUCCESS
                    )
                    
                    return "success"
                
                except ValidationError:
                    return "error"
            
            finally:
                # Close old database connections After
                close_old_connections()
        
        # Executor with two Thread
        with ThreadPoolExecutor(max_workers=2) as executor:
            futures = [
                executor.submit(complete),
                executor.submit(complete)
            ]
            
            results = [
                future.result()
                for future in futures
            ]
            
        self.assertEqual(
            results.count("success"),
            1
        )
        
        self.assertEqual(
            results.count("error"),
            1
        )
        
        payment.refresh_from_db()
        self.order.refresh_from_db()
        
        self.assertEqual(
            payment.status,
            Payment.Status.SUCCESS
        )
        
        self.assertEqual(
            self.order.status,
            Order.Status.PROCESSING
        )
        