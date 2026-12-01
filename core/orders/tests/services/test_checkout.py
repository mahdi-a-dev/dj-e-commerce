from cart.models import CartItem
from common.tests.factories import (
    accounts_factories as af,
)
from common.tests.factories import (
    cart_factories as cf,
)
from common.tests.factories import (
    products_factories as pf,
)
from django.test import TestCase

from orders.services import checkout


class TestCheckoutService(TestCase):
    """
    Test Checkout service.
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

        cls.product = pf.create_test_product(category=category, stock_quantity=5)

        cls.cart_item = cf.create_test_cart_item(
            cart=cls.cart, product=cls.product, quantity=3
        )

    def test_successful_checkout_will_empty_cart(self):
        """
        Test successful checkout will empty the cart.
        """
        checkout(self.user, self.address)

        self.assertFalse(CartItem.objects.filter(cart=self.cart).exists())
