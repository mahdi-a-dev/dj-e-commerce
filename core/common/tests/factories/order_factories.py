from orders.models import Order, OrderItem
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal


def create_test_order(user, address, **kwargs):
    """
    Create an order with consistent default snapshot data.
    """
    profile = user.profile
    
    full_name = " ".join(
        part
        for part in (profile.first_name, profile.last_name)
        if part
    ) or "Test User"
    
    defaults = {
        "user": user,
        "address": address,
        "full_name": full_name,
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
    """
    Create an order item with product snapshot data.
    """
    unit_price = kwargs.pop(
        "unit_price",
        product.price
    )
    
    discount_amount = kwargs.pop(
        "discount_amount",
        product.discount_amount * quantity
    )
    
    total_price = kwargs.pop(
        "total_price",
        unit_price * quantity - discount_amount
    )
    
    defaults = {
        "order": order,
        "product": product,
        "quantity": quantity,
        "product_title": product.title,
        "unit_price": unit_price,
        "discount_amount": discount_amount,
        "total_price": total_price
    }
    defaults.update(kwargs)
    
    return OrderItem.objects.create(**defaults)