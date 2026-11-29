from django.db import IntegrityError
from django.test import TestCase
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf
    
)
from cart.models import CartItem


class TestCartItemModel(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        cls.cart = cls.user.cart
        
        cls.category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=cls.category
        )
        
        cls.cart_item = cf.create_test_cart_item(
            cart=cls.cart,
            product=cls.product
        )

    def test_cart_item_model_entry(self):
        """
        Test CartItem model data insertion/types/field attributes
        """
        data = self.cart_item
        self.assertTrue(isinstance(data, CartItem))
        self.assertEqual(str(data), f"{self.product.title} - {data.cart.user.phone_number.as_national}")

    def test_unique_product_per_cart(self):
        """
        Test Saving a `CartItem` fails when the shopping cart and the product are not unique.
        """
        with self.assertRaises(IntegrityError):
            CartItem.objects.create(
                cart=self.cart,
                product=self.product,
                quantity=1
            )