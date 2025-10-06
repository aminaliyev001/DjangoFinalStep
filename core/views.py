from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Q
from .models import Product, Customer, Order
from .forms import ProductForm, CustomerForm, OrderForm, OrderItemFormSet

def home(request):
    return render(request, 'core/home.html')

def product_list(request):
    q = request.GET.get('q') or ''
    qs = Product.objects.all().order_by('-created_at')
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(sku__icontains=q))
    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    items = paginator.get_page(page)
    return render(request, 'core/product_list.html', {'items': items, 'q': q})

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Məhsul əlavə edildi')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'core/product_form.html', {'form': form, 'title': 'Yeni məhsul'})

def product_update(request, pk):
    obj = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Məhsul yenilendi')
            return redirect('product_list')
    else:
        form = ProductForm(instance=obj)
    return render(request, 'core/product_form.html', {'form': form, 'title': 'Məhsulu düzəlt'})

def product_delete(request, pk):
    obj = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Məhsul silindi')
        return redirect('product_list')
    return render(request, 'core/confirm_delete.html', {'title': 'Məhsulu sil', 'obj': obj})

def product_detail(request, slug):
    obj = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, 'core/product_detail.html', {'obj': obj})

def customer_list(request):
    q = request.GET.get('q') or ''
    qs = Customer.objects.all().order_by('-created_at')
    if q:
        qs = qs.filter(Q(full_name__icontains=q) | Q(email__icontains=q) | Q(phone__icontains=q))
    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    items = paginator.get_page(page)
    return render(request, 'core/customer_list.html', {'items': items, 'q': q})

def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Musteri əlavə edildi')
            return redirect('customer_list')
    else:
        form = CustomerForm()
    return render(request, 'core/customer_form.html', {'form': form, 'title': 'Yeni musteri'})

def customer_update(request, pk):
    obj = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Musteri yenilendi')
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=obj)
    return render(request, 'core/customer_form.html', {'form': form, 'title': 'Musterini duzelit'})

def customer_delete(request, pk):
    obj = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Musteri silindi')
        return redirect('customer_list')
    return render(request, 'core/confirm_delete.html', {'title': 'Musterini sil', 'obj': obj})

def order_list(request):
    status = request.GET.get('status') or ''
    qs = Order.objects.select_related('customer').order_by('-created_at')
    if status:
        qs = qs.filter(status=status)
    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    items = paginator.get_page(page)
    return render(request, 'core/order_list.html', {'items': items, 'status': status})

def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        formset = OrderItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                order = form.save()
                formset.instance = order
                formset.save()
                order.refresh_from_db()
                order.save()
            messages.success(request, 'Sifaris yaradıldı')
            return redirect('order_detail', pk=order.pk)
    else:
        form = OrderForm()
        formset = OrderItemFormSet()
    return render(request, 'core/order_form.html', {'form': form, 'formset': formset, 'title': 'Yeni sifariş'})

def order_detail(request, pk):
    obj = get_object_or_404(Order.objects.select_related('customer'), pk=pk)
    return render(request, 'core/order_detail.html', {'obj': obj})

def order_status_update(request, pk):
    obj = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            obj.status = new_status
            try:
                obj.save()
                messages.success(request, 'Status yeniləndi.')
            except ValidationError as e:
                messages.error(request, 'Stok kifayət etmir. Status dəyişdirilmədi.')
            return redirect('order_detail', pk=obj.pk)
    return render(request, 'core/order_status.html', {'obj': obj, 'choices': Order.STATUS_CHOICES})
    
import io
import pandas as pd
from django.http import HttpResponse
from django.utils import timezone
from .models import Product

def product_export_excel(request):
    qs = Product.objects.all().values('name','sku','price','qty_in_stock','is_active')
    df = pd.DataFrame(list(qs))
    if df.empty:
        df = pd.DataFrame(columns=['name','sku','price','qty_in_stock','is_active'])
    out = io.BytesIO()
    with pd.ExcelWriter(out, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Products')
    resp = HttpResponse(out.getvalue(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    resp['Content-Disposition'] = f'attachment; filename=products_{timezone.now().strftime("%Y%m%d_%H%M")}.xlsx'
    return resp

def product_export_csv(request):
    qs = Product.objects.all().values('name','sku','price','qty_in_stock','is_active')
    df = pd.DataFrame(list(qs))
    if df.empty:
        df = pd.DataFrame(columns=['name','sku','price','qty_in_stock','is_active'])
    csv_data = df.to_csv(index=False)
    resp = HttpResponse(csv_data, content_type='text/csv; charset=utf-8')
    resp['Content-Disposition'] = f'attachment; filename=products_{timezone.now().strftime("%Y%m%d_%H%M")}.csv'
    return resp

from django import forms

class ProductImportForm(forms.Form):
    file = forms.FileField()

def product_import(request):
    if request.method == 'POST':
        f = ProductImportForm(request.POST, request.FILES)
        if f.is_valid():
            file = f.cleaned_data['file']
            ext = file.name.lower().split('.')[-1]
            if ext in ['xlsx','xls']:
                df = pd.read_excel(file)
            else:
                df = pd.read_csv(file)
            df = df.fillna('')
            created = 0
            updated = 0
            for _, row in df.iterrows():
                name = str(row.get('name','')).strip()
                sku = str(row.get('sku','')).strip()
                price = row.get('price', 0)
                qty = int(row.get('qty_in_stock', 0)) if str(row.get('qty_in_stock','')).strip() != '' else 0
                is_active = row.get('is_active', True)
                if name and sku:
                    obj, ok = Product.objects.update_or_create(
                        sku=sku,
                        defaults={'name': name, 'price': price, 'qty_in_stock': qty, 'is_active': bool(is_active)},
                    )
                    if ok:
                        created += 1
                    else:
                        updated += 1
            from django.contrib import messages
            messages.success(request, f'Import tamamlandı. Yeni: {created}, Yenilənən: {updated}.')
            return redirect('product_list')
    else:
        f = ProductImportForm()
    return render(request, 'core/product_import.html', {'form': f})