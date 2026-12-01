from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin,
)
from common.tests.factories import accounts_factories as af
from common.tests.factories import cart_factories as cf
from common.tests.factories import products_factories as pf
from django.test import TestCase


class TestAddItemView(TestCase, AnonymousUserAccessMixin, AuthenticatedUserAccessMixin):
    url_name = "cart:update-quantity"
    valid_data = {"quantity": 4}

    expected_get_status = 405
    expected_post_status = 302

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        cls.cart = cls.user.cart

        cls.category = pf.create_test_category()

        cls.product = pf.create_test_product(category=cls.category, stock_quantity=4)

        cls.cart_item = cf.create_test_cart_item(cart=cls.cart, product=cls.product)

    def get_url_kwargs(self):
        return {"pk": self.cart_item.pk}

    def test_user_can_update_item_quantity(self):
        """
        Test user can update item quantity.
        """
        self.client.force_login(self.user)

        response = self.client.post(self.get_url(), self.valid_data)

        self.assertEqual(response.status_code, 302)

        self.cart_item.refresh_from_db()

        self.assertEqual(self.cart_item.quantity, 4)
