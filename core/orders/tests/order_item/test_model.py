from django.test import TestCase
from decimal import Decimal
from orders.models import OrderItem
from common.tests.factories import (
    accounts_factories as af,
    products_factories as pf,
    order_factories as of
)




class TestOrderItemModel(TestCase):
    """
    Test order item model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()
        cls.address = af.create_test_address(cls.user)
        
        cls.profile = cls.user.profile
        
        category = pf.create_test_category()
        
        cls.product = pf.create_test_product(
            category=category,
            price=Decimal(1000)
        )

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address
        )
        
        cls.order_item = of.create_test_order_item(
            order=cls.order,
            product=cls.product,
            quantity=3
        )
        
    def test_model_entry(self):
        """
        Test OrderItem model data insertion/types/field attributes
        """
        data = self.order_item
        self.assertTrue(isinstance(data, OrderItem))
        self.assertEqual(str(data), f"OrderItem-({data.product_title})")
        
        self.assertEqual(data.product_title, self.product.title)
        self.assertEqual(data.total_price, Decimal(3000))