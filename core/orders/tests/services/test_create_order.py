from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import create_order
from accounts.models import Address
from orders.models import Order
from decimal import Decimal

User = get_user_model()


class TestCreateOrderService(TestCase):
    """
    Test create order service.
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
    
    def test_creating_order(self):
        """
        Test user create order.
        """
        create_order(
            user=self.user,
            cart=self.cart,
            address=self.address
        )
        
        # Entering order's information
        full_name = f"{self.profile.first_name} {self.profile.last_name}"
        phone_number = self.user.phone_number.as_national
        province = self.address.province
        
        subtotal = Decimal(0)
        discount_amount = Decimal(0)
    
        for item in self.cart.items.select_related("product"):
            product = item.product
            
            subtotal += product.price * item.quantity
            discount_amount += product.discount_amount * item.quantity
        
        total = subtotal - discount_amount
        
        self.assertTrue(
            Order.objects.filter(
                user=self.user,
                full_name=full_name,
                phone_number=phone_number,
                shipping_province=province,
                subtotal=subtotal,
                discount_amount=discount_amount,
                total=total,
                status=Order.Status.PENDING_PAYMENT
            ).exists()
        )
        
    def test_profile_is_incomplete(self):
        """
        Test create order when user's profile is incomplete.
        """
        self.profile.first_name = ""
        self.profile.last_name = ""
        self.profile.save()

        with self.assertRaises(ValidationError):
            create_order(
                user=self.user,
                cart=self.cart,
                address=self.address
            )