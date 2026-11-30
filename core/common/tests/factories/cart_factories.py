from cart.models import CartItem

def create_test_cart_item(cart, product, quantity=1):
    """
    Create an cart item.
    """
    return CartItem.objects.create(
        cart=cart,
        product=product,
        quantity=quantity
    )



def create_test_cart_items(cart, products, quantity=1):
    """
    Create items with a specified number of products.
    """
    return CartItem.objects.bulk_create(
            [
                CartItem(
                    cart=cart,
                    product=product,
                    quantity=quantity
                )
                for product in products
            ]
        )

