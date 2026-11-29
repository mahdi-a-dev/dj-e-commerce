from django.core.exceptions import ValidationError
from django.test import TestCase
from orders.services import create_order
from orders.models import Order
from decimal import Decimal
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf
)


class TestCreateOrderService(TestCase):
    """
    Test create order service.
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
        
        cls.products = pf.create_test_products(
            category=category,
            stock_quantity=3,
            number_of_product=5
        )
        
        cls.cart_items = cf.create_test_cart_items(
            cart=cls.cart,
            products=cls.products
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