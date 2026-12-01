from datetime import timedelta

from common.tests.factories import (
    accounts_factories as af,
)
from common.tests.factories import (
    order_factories as of,
)
from common.tests.factories import (
    payment_factories as pf,
)
from django.test import TestCase
from django.utils import timezone

from payment.models import Payment
from payment.services import cancel_expireds


class TestCancelExpiredsService(TestCase):
    """
    Test cancel expireds service.
    """

    @classmethod
    def setUpTestData(cls):
        cls.user = af.create_test_user()

        cls.address = af.create_test_address(cls.user)

        cls.order = of.create_test_order(
            user=cls.user,
            address=cls.address,
        )

        cls.payment = pf.create_test_payment(
            order=cls.order, expired=timezone.now() - timedelta(seconds=1)
        )

    def test_cancel_expired_payment(self):
        """
        Test cancel expired payment.
        """
        cancel_expireds()

        self.payment.refresh_from_db()

        self.assertEqual(self.payment.status, Payment.Status.CANCELED)
