from django.core.exceptions import ValidationError
from django.test import TestCase
from orders.services import cancel_order
from orders.models import Order
from decimal import Decimal
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf,
    order_factories as of
)


class TestCancelOrderService(TestCase):
    """
    Test cancel order service service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        
        cls.profile = cls.user.profile
        
        cls.profile.first_name = "Mohammad"
        cls.profile.last_name = "ahmadi"
        cls.profile.save()
        
        cls.cart = cls.user.cart
        
        cls.address = af.create_test_address(cls.user)
        
        category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=category,
            price=Decimal(1000),
            stock_quantity=10
        )
        
        cls.cart_item = cf.create_test_cart_item(
            cart=cls.cart,
            product=cls.product,
            quantity=2
        )

        cls.order = of.create_test_order(
            user=cls.user,
            profile=cls.profile,
            address=cls.address,
            subtotal=Decimal(2000),
            discount_amount=Decimal(0),
            total=Decimal(2000)
        )
        
        cls.order_item = of.create_test_order_item(
            order=cls.order,
            product=cls.product,
            quantity=cls.cart_item.quantity
        )
        
        
    def test_cancelling_order_will_return_product_quantity_stock(self):
        """
        Test cancelling order will return product quantity stock.
        """
        # Before the cancellation.
        self.assertEqual(
            self.product.stock_quantity,
            10
        )
        
        cancel_order(self.order)
        
        self.product.refresh_from_db()
        
        # After the cancellation.
        self.assertEqual(
            self.product.stock_quantity,
            12
        )
        
    def test_cancelling_order_will_set_order_status_to_cancel(self):
        """
        Test cancelling order will set order status to CANCEL.
        """
        cancel_order(self.order)
             
        self.order.refresh_from_db()
           
        self.assertTrue(
            Order.objects.filter(
                user=self.user,
                status=Order.Status.CANCELED
            ).exists()
        )
    
    def test_cancel_order_when_order_status_is_not_pending_payment(self):
        """
        Test cancel order when order status is not pending payment.
        """
        self.order.status = Order.Status.PROCESSING
        self.order.save(update_fields=["status"])
        
        with self.assertRaises(ValidationError):
            cancel_order(self.order)