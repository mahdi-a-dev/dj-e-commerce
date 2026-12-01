from cart.models import Cart
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from accounts.models import Profile

user_model = get_user_model()


@receiver(post_save, sender=user_model)
def create_user_profile(sender, instance, created, **kwargs):
    """
    When a user registers, a profile is created for them.
    """
    if created:
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=user_model)
def create_user_cart(sender, instance, created, **kwargs):
    """
    When a user registers, a cart is created for them.
    """
    if created:
        Cart.objects.get_or_create(user=instance)
