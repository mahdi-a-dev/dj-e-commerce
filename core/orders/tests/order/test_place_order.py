from django.test import TestCase
from django.urls import reverse
from orders.models import Order
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf,
)
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class TestPlaceOrderView(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test place order view.
    """
    url_name = "orders:place-order"
    
    expected_get_status = 405
    expected_post_status = 302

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
            category=category,
            stock_quantity=5,
            number_of_product=3
        )
        
        cls.cart_items = cf.create_test_cart_items(
            cart=cls.cart,
            products=cls.products,
            quantity=1
        )
    
    def get_url(self):
        return reverse(
            "orders:place-order"
        )
    
    def get_valid_data(self):
        return {"address": self.address.pk}
        
    def test_place_order(self):
        """
        Test user's placing order.
        """
        self.client.force_login(self.user)
        
        response = self.client.post(
            self.get_url(),
            self.get_valid_data()
        )
        
        self.assertEqual(response.status_code, 302)
        
        self.assertTrue(
            Order.objects.filter(
                user=self.user,
                address=self.address,
            ).exists()
        )
        
        order = Order.objects.get(
            user=self.user,
            address=self.address
        )

        self.assertRedirects(response, reverse("payment:page", kwargs={"order_key": order.order_key}))