from django import forms
from django.forms import inlineformset_factory
from .models import Product, Customer, Order, OrderItem

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'sku', 'price', 'qty_in_stock', 'is_active']
        labels = {
            'name': 'Məhsul adı',
            'sku': 'SKU',
            'price': 'Qiymət',
            'qty_in_stock': 'Stok miqdarı',
            'is_active': 'Aktiv',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'sku': forms.TextInput(attrs={'class':'form-control'}),
            'price': forms.NumberInput(attrs={'class':'form-control'}),
            'qty_in_stock': forms.NumberInput(attrs={'class':'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['full_name', 'email', 'phone']
        labels = {
            'full_name': 'Ad Soyad',
            'email': 'E-poçt',
            'phone': 'Telefon',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'phone': forms.TextInput(attrs={'class':'form-control'}),
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'status']
        labels = {
            'customer': 'Müştəri',
            'status': 'Status',
        }
        widgets = {
            'customer': forms.Select(attrs={'class':'form-select'}),
            'status': forms.Select(attrs={'class':'form-select'}),
        }

class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['product', 'qty', 'unit_price']
        labels = {
            'product': 'Məhsul',
            'qty': 'Miqdar',
            'unit_price': 'Qiymət',
        }
        widgets = {
            'product': forms.Select(attrs={'class':'form-select'}),
            'qty': forms.NumberInput(attrs={'class':'form-control'}),
            'unit_price': forms.NumberInput(attrs={'class':'form-control'}),
        }

OrderItemFormSet = inlineformset_factory(
    Order, OrderItem, form=OrderItemForm, extra=1, can_delete=True
)