from django.test import TestCase
from decimal import Decimal
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    cart_factories as cf,  
)
from common.tests.accress_mixin import (
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
)


class TestCheckoutView(
    TestCase,
    AnonymousUserAccessMixin,
    AuthenticatedUserAccessMixin
    ):
    """
    Test checkout view.
    """
    url_name = "orders:checkout"
    
    expected_get_status = 200
    expected_post_status = 405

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
        
    def test_checkout_page_content(self):
        """
        Test checkout page for expected content.
        """
        subtotal = Decimal(0)
        discount_total = Decimal(0)
            
        number_of_items = 0
            
        items = self.cart.items.select_related("product")
        
        for item in items:
            product = item.product
            quantity = item.quantity
            
            subtotal += product.price * quantity
            discount_total += product.discount_amount * quantity
            
            number_of_items += 1 * quantity
        
        total = subtotal - discount_total
        
        self.client.force_login(self.user)
        
        response = self.client.get(
            self.get_url()
        )
        
        self.assertContains(response, self.profile.first_name)
        self.assertContains(response, self.address.full_address)
        self.assertContains(response, number_of_items)
        self.assertContains(response, total)
