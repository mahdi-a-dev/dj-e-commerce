from django.test import TestCase
from django.urls import reverse
from decimal import Decimal
from common.tests.factories import (
    accounts_factories as af,
    order_factories as of,  
)
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class TestOrderDetailView(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test order detail view.
    """
    url_name = "orders:detail"
    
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

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address
            
        )
        
    def get_url_kwargs(self):
        return {"order_key": self.order.order_key}

    def test_user_only_can_see_own_orders(self):
        """
        Test user can only see own orders.
        """
        user = af.create_test_user(
            phone_number="09190000000"
        )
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
            total=Decimal(500)
        )
        
        self.client.force_login(self.user)
        
        response = self.client.get(
            self.get_url()
        )
                
        self.assertContains(response, self.order.total)
        self.assertNotContains(response, order.total)
        
        # User request another user's order
        response = self.client.get(
            reverse(
                self.url_name,
                kwargs={
                    "order_key": order.order_key
                }
            )
        )
        
        self.assertEqual(response.status_code, 404)