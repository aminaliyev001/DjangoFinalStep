import pytest
from decimal import Decimal
from core.models import Product, Customer, Order, OrderItem

@pytest.mark.django_db
def test_order_paid_reduces_stock():
    p = Product.objects.create(
        name="Test Product", sku="SKU_TEST", price=Decimal("10.00"), qty_in_stock=5, is_active=True
    )
    c = Customer.objects.create(full_name="Test User")

    o = Order.objects.create(customer=c)
    OrderItem.objects.create(order=o, product=p, qty=2, unit_price=p.price)
    o.refresh_from_db()

    assert o.total == Decimal("20.00")

    o.status = Order.STATUS_PAID
    o.save()
    p.refresh_from_db()
    assert p.qty_in_stock == 3