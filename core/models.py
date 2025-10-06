from decimal import Decimal
from django.db import models, transaction
from django.utils.text import slugify
from django.utils import timezone
from django.core.exceptions import ValidationError

class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    sku = models.CharField(max_length=64, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    qty_in_stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.price < 0:
            raise ValidationError("Price cannot be negative.")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Customer(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=32, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.full_name


class Order(models.Model):
    STATUS_NEW = "NEW"
    STATUS_PAID = "PAID"
    STATUS_SHIPPED = "SHIPPED"
    STATUS_CANCELED = "CANCELED"
    STATUS_CHOICES = [
        (STATUS_NEW, "NEW"),
        (STATUS_PAID, "PAID"),
        (STATUS_SHIPPED, "SHIPPED"),
        (STATUS_CANCELED, "CANCELED"),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_NEW)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def update_total(self):
        total = self.items.aggregate(s=models.Sum("line_total"))["s"] or Decimal("0.00")
        if total != self.total:
            self.total = total
            super().save(update_fields=["total", "updated_at"])

    def save(self, *args, **kwargs):
        old_status = None
        if self.pk:
            old_status = Order.objects.only("status").get(pk=self.pk).status
        with transaction.atomic():
            super().save(*args, **kwargs)
            self.update_total()
            if old_status != self.STATUS_PAID and self.status == self.STATUS_PAID:
                items = list(self.items.select_related("product"))
                for it in items:
                    if it.qty > it.product.qty_in_stock:
                        raise ValidationError("Insufficient stock.")
                for it in items:
                    p = it.product
                    p.qty_in_stock = p.qty_in_stock - it.qty
                    p.save(update_fields=["qty_in_stock", "updated_at"])

    def __str__(self):
        return f"Order #{self.pk}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="order_items")
    qty = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    line_total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))

    def clean(self):
        if self.qty <= 0:
            raise ValidationError("Quantity must be greater than zero.")
        if self.unit_price < 0:
            raise ValidationError("Unit price cannot be negative.")

    def save(self, *args, **kwargs):
        if not self.unit_price or self.unit_price == Decimal("0.00"):
            self.unit_price = self.product.price
        self.line_total = (self.unit_price or Decimal("0.00")) * Decimal(self.qty)
        super().save(*args, **kwargs)
        self.order.update_total()

    def __str__(self):
        return f"{self.product} x {self.qty}"