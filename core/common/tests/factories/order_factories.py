from orders.models import Order, OrderItem
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal


def create_test_order(user, profile,  address, **kwargs):
    defaults = {
        "user": user,
        "address": address,
        "full_name": profile.first_name + " " + profile.last_name,
        "phone_number": user.phone_number.as_national,
        "shipping_province": address.province,
        "shipping_city": address.city,
        "shipping_postal_code": address.postal_code,
        "shipping_full_address": address.full_address,
        "status": Order.Status.PENDING_PAYMENT,
        "expired": timezone.now() + timedelta(minutes=15),
        "subtotal": Decimal(1000),
        "discount_amount": Decimal(200),
        "total": Decimal(800)
    }
    defaults.update(**kwargs)
    
    return Order.objects.create(**defaults)

def create_test_order_item(order, product, quantity, **kwargs):
    defaults = {
        "order": order,
        "product": product,
        "quantity": quantity,
        "unit_price": product.price,
        "discount_amount": Decimal(0),
        "total_price": product.price * quantity
    }
    defaults.update(kwargs)
    
    return OrderItem.objects.create(**defaults)