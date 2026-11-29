from django.test import TestCase
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf
)
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class TestCartDetailView(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test CartDetailView.
    """
    url_name = "cart:detail"
    
    expected_get_status = 200
    expected_post_status = 405
    
    @classmethod
    def setUpTestData(cls):
        # The user to test cart
        cls.user = af.create_test_user()
        
        # The other user
        cls.other_user = af.create_test_user(
            phone_number="09190000000",
        )
        
        # Users carts
        cls.cart = cls.user.cart
        cls.other_cart = cls.other_user.cart
        
        category = pf.create_test_category()
        
        products = pf.create_test_products(
            category=category,
            stock_quantity=5,
            number_of_product=3
        )
        
        # Items present in the user's cart
        cls.cart_items = cf.create_test_cart_items(
            cart=cls.cart,
            products=products,
            
        )
        
        other_product =pf.create_test_product(
            category=category
        )
        
        # An item that is not present in the user's cart
        cf.create_test_cart_item(
            cart=cls.other_cart,
            product=other_product
        )
        
    def test_user_can_see_own_cart_items(self):
        """
        The user can only view items that belong to their own cart.
        """
        self.client.force_login(self.user)
        
        response = self.client.get(
            self.get_url()
        )
        
        self.assertEqual(response.status_code, 200)
        
        self.assertQuerySetEqual(
            response.context["cart_items"],
            self.cart_items,
            ordered=False
        )
        
    def test_user_cannot_see_other_users_cart_items(self):
        """
        The user cannot view items that do not belong to their own cart.
        """
        self.client.force_login(self.user)
        
        response = self.client.get(
            self.get_url()
        )
        
        self.assertEqual(response.status_code, 200)
        
        cart_items = response.context["cart_items"]
        
        self.assertEqual(
            {item.cart.id for item in cart_items},
            {self.cart.id}
        )