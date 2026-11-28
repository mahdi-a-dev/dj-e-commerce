from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import validate_cart
from accounts.models import Address

User = get_user_model()


class TestValidateCartService(TestCase):
    """
    Test validate cart service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            phone_number="09100000000",
            password="test-123"
        )
        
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
            title="product-1",
            slug="product-1",
            price=23400,
            main_image="product",
            stock_quantity=5,
        )
        
        cls.cart_item = CartItem.objects.create(
            cart=cls.cart,
            product=cls.product
        )
    
    def test_cart_is_empty(self):
        """
        Test validate user cart when cart is empty.
        """
        self.cart_item.delete()

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
    
    def test_user_is_not_owner(self):
        """
        Test validate cart when user is not owner.
        """
        another_user = User.objects.create_user(
            phone_number="09190000000",
            password="test-123"
        )
        
        with self.assertRaises(ValidationError):
            validate_cart(
                user=another_user,
                cart=another_user.cart,
                address=self.address
            )
    
    def test_product_is_inactive(self):
        """
        Test validate cart when product is inactive.
        """
        
        # Set product status to inactive
        self.product.is_active = False
        self.product.save(update_fields=["is_active"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
            
    def test_product_is_not_of_stock(self):
        """
        Test validate cart when product is out of stock.
        """
        
        # Set product quantity to 0
        self.product.stock_quantity = 0
        self.product.save(update_fields=["stock_quantity"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )
    
    def test_product_stock_is_insufficient(self):
        """
        Test validate cart when product stock is insufficient.
        """
        
        # Set the product quantity to an amount greater than the stock level
        self.cart_item.quantity = 6
        self.cart_item.save(update_fields=["quantity"])

        with self.assertRaises(ValidationError):
            validate_cart(
                user=self.user,
                cart=self.cart,
                address=self.address
            )