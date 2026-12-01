from payment.models import Payment
from django.utils import timezone
from datetime import timedelta


def create_test_payment(order, **kwargs):
    """
    Create a payment with consistent default data.
    """
    defaults = {
        "order": order,
        "amount": order.total,
        "status": Payment.Status.PENDING,
        "expired": timezone.now() + timedelta(minutes=5)
    }
    defaults.update(kwargs)
    
    return Payment.objects.create(**defaults)

