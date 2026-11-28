from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from products.models import Category, Product
from cart.models import CartItem
from orders.services import update_product_stock
from accounts.models import Address

User = get_user_model()


class TestUpdateProductStockService(TestCase):
    """
    Test update product stock service.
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
    
    def test_updating_product_stock(self):
        """
        Test update product stock.
        """
        update_product_stock(self.cart)
        
        self.product.refresh_from_db()
        
        self.assertEqual(
            self.product.stock_quantity,
            2
        )
    
    def test_update_when_product_is_out_of_stock(self):
        """
        Test update when product is out of stock.
        """
        
        # Set product quantity to 0
        self.product.stock_quantity = 0
        self.product.save(update_fields=["stock_quantity"])
        
        with self.assertRaises(ValidationError):
            update_product_stock(self.cart)
    
    def test_update_when_product_stock_is_insufficient(self):
        """
        Test update when product stock is insufficient.
        """
        
        # Set item quantity to an amount greater than the stock level
        self.cart_item.quantity = 6
        self.cart_item.save(update_fields=["quantity"])
        
        with self.assertRaises(ValidationError):
            update_product_stock(self.cart)