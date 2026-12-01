from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin,
)
from common.tests.factories import (
    accounts_factories as af,
)
from common.tests.factories import (
    products_factories as pf,
)
from django.test import TestCase

from cart.models import CartItem


class TestRemoveItemView(
    TestCase, AnonymousUserAccessMixin, AuthenticatedUserAccessMixin
):
    """
    Test remove item view.
    """

    url_name = "cart:remove"

    expected_get_status = 405
    expected_post_status = 302

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()

        cls.cart = cls.user.cart

        cls.category = pf.create_test_category()

        cls.product = pf.create_test_product(category=cls.category)

        CartItem.objects.create(cart=cls.cart, product=cls.product)

    def get_url_kwargs(self):
        return {"product_pk": self.product.pk}

    def test_user_can_remove_item(self):
        """
        Test user can remove item.
        """
        self.client.force_login(self.user)

        response = self.client.post(self.get_url())

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            CartItem.objects.filter(cart=self.cart, product=self.product).exists()
        )
