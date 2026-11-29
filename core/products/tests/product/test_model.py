from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from common.tests.factories import products_factories as f
from products.models import Product
from decimal import Decimal


class TestProductModel(TestCase):
    """
    Test product model.
    """
    @classmethod
    def setUpTestData(cls):
        cls.category = f.create_test_category()
        cls.data1 = f.create_test_product(
            category=cls.category,
            title="Pc",
            stock_quantity=3
        )
        cls.data2 = f.create_test_product(
            category=cls.category,
            title="Tv",
            stock_quantity=10,
            is_active=False
        )

    def test_products_model_entry(self):
        """
        Test product model data insertion/types/field attributes
        """
        data = self.data1
        self.assertTrue(isinstance(data, Product))
        self.assertEqual(str(data), "Pc")

    def test_products_url(self):
        """
        Test product model slug and URL reverse
        """
        data = self.data1
        url = reverse("products:detail", args=[data.pk, data.slug])
        self.assertEqual(url, f"/products/{data.pk}/{data.slug}/")
        response = self.client.get(
            reverse("products:detail", args=[data.pk, data.slug])
        )
        self.assertEqual(response.status_code, 200)

    def test_price_cannot_be_negative(self):
        """
        Test product fails to save when price is negative
        """
        with self.assertRaises(IntegrityError), transaction.atomic():
            f.create_test_product(
                category=self.category,
                price=Decimal(-1)
            )

    def test_is_in_stock(self):
        """
        Test is_in_stock method
        """
        product = f.create_test_product(
            category=self.category,
            stock_quantity=0
        )

        self.assertFalse(product.is_in_stock)
        self.assertTrue(self.data1.is_in_stock)

    def test_is_low_stock(self):
        """
        Test is_low_stock method
        """
        self.assertFalse(self.data2.is_low_stock)
        self.assertTrue(self.data1.is_low_stock)
