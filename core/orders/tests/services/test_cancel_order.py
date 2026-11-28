from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import cancel_order
from accounts.models import Address
from orders.models import Order, OrderItem
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal

User = get_user_model()


class TestCancelOrderService(TestCase):
    """
    Test cancel order service service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            phone_number="09100000000",
            password="test-123"
        )
        
        cls.profile = cls.user.profile
        
        cls.profile.first_name = "Mohammad"
        cls.profile.last_name = "ahmadi"
        cls.profile.save()
        
        cls.cart = cls.user.cart
        
        cls.address = Address.objects.create(
            user=cls.user,
            title="home",
            province="Qazvin",
            city="Qazvin",
            postal_code="3345454502",
            full_address="user address"
        )
        
        category = Category.objects.create(
            name="tech",
            slug="tech"
        )
        
        cls.product = Product.objects.create(
            category_id=category.pk,
            title=f"product",
            slug=f"product",
            price=1000,
            main_image="product",
            stock_quantity=10
        )
        
        cls.cart_item = CartItem.objects.create(
            cart=cls.cart,
            product=cls.product,
            quantity=3

        )
        
        full_name = f"{cls.profile.first_name} {cls.profile.last_name}"
        now = timezone.now()

        cls.order = Order.objects.create(
            user=cls.user,
            address=cls.address,
            full_name=full_name,
            phone_number=cls.user.phone_number.as_national,
            
            shipping_province=cls.address.province,
            shipping_city=cls.address.city,
            shipping_postal_code=cls.address.postal_code,
            shipping_full_address=cls.address.full_address,
            
            status=Order.Status.PENDING_PAYMENT,
            expired=now + timedelta(minutes=15),
            subtotal=Decimal(2000),
            discount_amount=Decimal(0),
            total=Decimal(2000)
        )
        
        cls.order_item = OrderItem.objects.create(
            order=cls.order,
            product=cls.product,
            quantity=cls.cart_item.quantity,
            unit_price=cls.product.price,
            discount_amount=Decimal(0),
            total_price=Decimal(2000)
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
            13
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