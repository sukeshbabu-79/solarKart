from django.db import models
from django.conf import settings
# Create your models here.
class Cart(models.Model):
    user=models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cart'
    )
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'cart of{self.user.username}'


class CartItem(models.Model):
    cart=models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items'
    )
    products=models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE
    )
    quantity=models.PositiveIntegerField(default=1)
    def __str__(self):
        return f"{self.quantity} X {self.products.title}"

