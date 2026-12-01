from common.tests.factories import accounts_factories as af
from common.tests.factories import cart_factories as cf
from common.tests.factories import order_factories as of
from common.tests.factories import products_factories as pf
from django.test import TestCase

from orders.models import OrderItem
from orders.services import create_order_items


class TestCreateOrderItemsService(TestCase):
    """
    Test create order item service.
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
            category=category, stock_quantity=3, number_of_product=5
        )

        cls.cart_items = cf.create_test_cart_items(cart=cls.cart, products=cls.products)

        cls.order = of.create_test_order(user=cls.user, address=cls.address)

    def test_creating_order_items(self):
        """
        Test user create order item.
        """
        create_order_items(
            order=self.order,
            cart=self.cart,
        )

        for product in self.products:
            self.assertTrue(OrderItem.objects.filter(order=self.order, product=product))
