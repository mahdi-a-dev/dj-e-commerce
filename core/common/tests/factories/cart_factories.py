from cart.models import CartItem

def create_test_cart_item(cart, product, quantity=1):
    return CartItem.objects.create(
        cart=cart,
        product=product,
        quantity=quantity
    )



def create_test_cart_items(cart, products, quantity=1):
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

