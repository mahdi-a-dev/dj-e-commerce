from decimal import Decimal

from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin,
)
from common.tests.factories import (
    accounts_factories as af,
)
from common.tests.factories import (
    order_factories as of,
)
from django.test import TestCase


class TestOrderListView(
    TestCase, AnonymousUserAccessMixin, AuthenticatedUserAccessMixin
):
    """
    Test order list view.
    """

    url_name = "orders:list"

    expected_get_status = 200
    expected_post_status = 405

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        cls.profile = cls.user.profile

        cls.profile.first_name = "Mohammad"
        cls.profile.last_name = "ahmadi"
        cls.profile.save()

        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(user=cls.user, address=cls.address)

    def test_user_can_only_see_own_orders(self):
        """
        Test user can only see own orders.
        """
        user = af.create_test_user(phone_number="09190000000")
        profile = user.profile

        profile.first_name = "Ali"
        profile.last_name = "ahmadi"
        profile.save()

        address = af.create_test_address(user)

        order = of.create_test_order(
            user=user,
            address=address,
            subtotal=Decimal(500),
            discount_amount=Decimal(0),
            total=Decimal(500),
        )
        self.client.force_login(self.user)

        response = self.client.get(self.get_url())

        from .helper import to_persian_digits

        self.assertContains(response, to_persian_digits(self.order.total))
        self.assertNotContains(response, to_persian_digits(order.total))
