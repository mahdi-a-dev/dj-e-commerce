from django.contrib.auth import get_user_model
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import checkout
from accounts.models import Address


User = get_user_model()


class TestCheckoutService(TestCase):
    """
    Test Checkout service.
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
            title=f"product-1",
            slug=f"product-1",
            price="1000",
            main_image="product",
            stock_quantity=5
        )
        
        cls.cart_item = CartItem.objects.create(
            cart=cls.cart,
            product=cls.product,
            quantity=3
        )
    
    def test_successful_checkout_will_empty_cart(self):
        """
        Test successful checkout will empty the cart.
        """
        checkout(self.user, self.address)
        
        self.assertFalse(
            CartItem.objects.filter(
                cart=self.cart
            ).exists()
        )