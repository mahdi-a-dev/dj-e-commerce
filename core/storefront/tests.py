from datetime import timedelta

from common.tests.factories import products_factories as f
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from products.models import Discount


class TestFrontView(TestCase):
    """
    Test Store Front view.
    """

    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("storefront:front")

        cls.category = f.create_test_category()

        cls.discount = Discount.objects.create(
            name="Black Friday",
            percentage=50,
            start_date=timezone.localdate(),
            end_date=timezone.localdate() + timedelta(days=2),
        )

        cls.active_products = f.create_test_products(
            category=cls.category, stock_quantity=1, number_of_product=5
        )

        cls.inactive_product = f.create_test_product(
            category=cls.category, title="Pc", is_active=False
        )

    def test_only_active_products_are_displayed(self):
        """
        Tets view only active products are displayed.
        """
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        expected_products = sorted(
            self.active_products,
            key=lambda product: (product.created, product.pk),
            reverse=True,
        )
        products = response.context["products"]

        self.assertCountEqual(products, expected_products)

        self.assertEqual(list(products), expected_products)

        self.assertNotContains(response, self.inactive_product)

    def test_discunted_product(self):
        """
        Test view show discounted product.
        """
        product = f.create_test_product(category=self.category, discount=self.discount)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        products = response.context["latest_discounted_products"]

        self.assertIn(
            product,
            products,
        )
