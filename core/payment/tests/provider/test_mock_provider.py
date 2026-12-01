from django.test import TestCase
from payment.providers.mock.mock_provider import mock_provider
from payment.models import Payment
from django.core.exceptions import ValidationError


class TestMockProvider(TestCase):
    """
    Test mock provider.
    """
    def test_success_status(self):
        """
        Test success status.
        """
        status = mock_provider.process("success")
        
        self.assertEqual(
            status,
            Payment.Status.SUCCESS
        )
        
    def test_success_status(self):
        """
        Test failed status.
        """
        status = mock_provider.process("failed")
        
        self.assertEqual(
            status,
            Payment.Status.FAILED
        )
    
    def test_invalid_statuses(self):
        """
        Test invalid statuses.
        """
        with self.assertRaises(ValidationError):
            mock_provider.process("canceled")
        
        with self.assertRaises(ValidationError):
            mock_provider.process("pending")