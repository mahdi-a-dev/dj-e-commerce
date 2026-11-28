from accounts.models import Address
from django.contrib.auth import get_user_model
from django.test import TestCase
from decimal import Decimal
from orders.models import Order
from django.utils import timezone
from datetime import timedelta
from orders.models import OrderItem
from products.models import Product, Category

User = get_user_model()


class TestOrderItemModel(TestCase):
    """
    Test order item model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            phone_number="09101478512",
            password="user-password-123"
        )
        cls.address = Address.objects.create(
            user=cls.user,
            title="home address",
            province="qazvin",
            city="abyek",
            postal_code="3325214502",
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
            price="1000",
            main_image="product",
            stock_quantity=5
        )

        cls.order = Order.objects.create(
            user=cls.user,
            address=cls.address,
            full_name=cls.user.profile.first_name + " " + cls.user.profile.last_name,
            phone_number=cls.user.phone_number.as_national,
            shipping_province=cls.address.province,
            shipping_city=cls.address.city,
            shipping_postal_code=cls.address.postal_code,
            shipping_full_address=cls.address.full_address,
            expired=timezone.now() + timedelta(minutes=15),
            subtotal=Decimal(1000),
            discount_amount=Decimal(200),
            total=Decimal(800)
        )
        
        cls.order_item = OrderItem.objects.create(
            order=cls.order,
            product=cls.product,
            product_title=cls.product.title,
            unit_price=Decimal(1000),
            quantity=3,
            discount_amount=Decimal(0),
            total_price=Decimal(3000)
        )
        
    def test_model_entry(self):
        """
        Test OrderItem model data insertion/types/field attributes
        """
        data = self.order_item
        self.assertTrue(isinstance(data, OrderItem))
        self.assertEqual(str(data), f"OrderItem-({data.product_title})")
        
        self.assertEqual(data.total_price, Decimal(3000))