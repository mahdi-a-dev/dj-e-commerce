from django.contrib.auth import get_user_model
from accounts.models import Address

User = get_user_model()


def create_test_user(**kwargs):
    """
    Create an user with consistent default data.
    """
    defaults = {
        "phone_number": "09100000000",
        "password":"test-123"
    }
    defaults.update(kwargs)
    
    return User.objects.create_user(**defaults)

def create_test_address(user, **kwargs):
    """
    Create an address with consistent default data.
    """
    defaults = {
        "user": user,
        "title": "Home",
        "province": "Tehran",
        "city": "Tehran",
        "postal_code": "3300000000",
        "full_address": "User address"
    }
    defaults.update(kwargs)
    
    return Address.objects.create(**defaults)