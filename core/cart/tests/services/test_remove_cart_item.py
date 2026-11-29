from django.test import TestCase
from cart.services import remove_cart_item
from cart.models import CartItem
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf 
)


class TestRemoveCartItemService(TestCase):
    """
    Test remove cart item service.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()

        cls.cart = cls.user.cart
        
        cls.category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=cls.category
        )
        
        cf.create_test_cart_item(
            cart=cls.cart,
            product=cls.product
        )
    
    def test_remove_cart_item(self):
        """
        Test remove a cart item.
        """
        remove_cart_item(self.cart, self.product.pk)
        
        self.assertFalse(
            CartItem.objects.filter(
                cart=self.cart,
                product=self.product
            ).exists()
        )