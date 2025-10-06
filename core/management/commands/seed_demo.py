from django.core.management.base import BaseCommand
from decimal import Decimal
from core.models import Product, Customer, Order, OrderItem

class Command(BaseCommand):
    def handle(self, *args, **options):
        p1, _ = Product.objects.get_or_create(sku='SKU001', defaults={'name':'Qələm','price':Decimal('1.50'),'qty_in_stock':100,'is_active':True})
        p2, _ = Product.objects.get_or_create(sku='SKU002', defaults={'name':'Dəftər','price':Decimal('3.20'),'qty_in_stock':80,'is_active':True})
        p3, _ = Product.objects.get_or_create(sku='SKU003', defaults={'name':'Çanta','price':Decimal('25.00'),'qty_in_stock':20,'is_active':True})
        c1, _ = Customer.objects.get_or_create(full_name='Aysel Məmmədova', email='aysel@example.com', phone='0501112233')
        c2, _ = Customer.objects.get_or_create(full_name='Murad Əliyev', email='murad@example.com', phone='0514445566')
        o = Order.objects.create(customer=c1)
        OrderItem.objects.create(order=o, product=p1, qty=2, unit_price=p1.price)
        OrderItem.objects.create(order=o, product=p2, qty=1, unit_price=p2.price)
        o.save()
        self.stdout.write('elave oplundu')