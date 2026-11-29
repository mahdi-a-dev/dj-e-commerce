from datetime import timedelta

from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone
from common.tests.factories import products_factories as f
from products.models import Discount


class TestDiscountModel(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = f.create_test_category()
        cls.product1 = f.create_test_product(
            category=cls.category,
            title="Pc"
        )
        cls.product2 = f.create_test_product(
            category=cls.category,
            title="Tv",
            is_active=False
        )
        cls.data = Discount.objects.create(
            name="Discount",
            percentage=50,
            start_date=timezone.localdate(),
            end_date=timezone.localdate() + timedelta(days=10),
        )

    def test_discount_model_entry(self):
        """
        Test discount model data insertion/types/field attributes
        """
        data = self.data
        self.assertTrue(isinstance(data, Discount))
        self.assertEqual(str(data), "Discount")

    def test_is_valid(self):
        """
        Test discount is valid
        """
        self.assertTrue(self.data.is_valid)

        self.data.is_active = False
        self.data.save(update_fields=["is_active"])

        self.assertFalse(self.data.is_valid)

    def test_percentage_must_be_between_1_and_100(self):
        """
        Test Discount fails to save when percenttage is not between 1 and 100
        """
        # little than 1
        with self.assertRaises(IntegrityError), transaction.atomic():
            Discount.objects.create(
                name="discount1",
                percentage=0,
                start_date=timezone.localdate(),
                end_date=timezone.localdate() + timedelta(days=10),
            )

        # greatter then 100
        with self.assertRaises(IntegrityError), transaction.atomic():
            Discount.objects.create(
                name="discount1",
                percentage=101,
                start_date=timezone.localdate(),
                end_date=timezone.localdate() + timedelta(days=10),
            )

    def test_start_date_must_be_little_than_end_date(self):
        """
        Test Discount fails to save when start_date is not little than end_date
        """
        with self.assertRaises(IntegrityError), transaction.atomic():
            Discount.objects.create(
                name="discount",
                percentage=50,
                start_date=timezone.localdate(),
                end_date=timezone.localdate() - timedelta(days=1),
            )
