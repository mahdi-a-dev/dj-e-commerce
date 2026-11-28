from django.contrib.auth import get_user_model
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import create_order_items
from accounts.models import Address
from orders.models import Order, OrderItem
from decimal import Decimal
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


class TestCreateOrderItemsService(TestCase):
    """
    Test create order item service.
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
        
        cls.products = Product.objects.bulk_create(
            [
                Product(
                    category_id=category.pk,
                    title=f"product {i}",
                    slug=f"product-{i}",
                    price="1000",
                    main_image="product",
                    stock_quantity=5
                )
                for i in range(3)
            ]
        )
        
        cls.cart_items = CartItem.objects.bulk_create(
            [
                CartItem(
                    cart=cls.cart,
                    product=product
                )
                for product in cls.products
            ]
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
            subtotal=Decimal(1000),
            discount_amount=Decimal(120),
            total=Decimal(880)
        )
    
    def test_creating_order_items(self):
        """
        Test user create order item.
        """
        create_order_items(
            order=self.order,
            cart=self.cart,
        )

        for product in self.products:
            self.assertTrue(
                OrderItem.objects.filter(
                    order=self.order,
                    product=product
                )
            )
            