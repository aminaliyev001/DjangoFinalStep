from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('mehsullar/', views.product_list, name='product_list'),
    path('mehsullar/yeni/', views.product_create, name='product_create'),
    path('mehsullar/<int:pk>/duzelt/', views.product_update, name='product_update'),
    path('mehsullar/<int:pk>/sil/', views.product_delete, name='product_delete'),
    path('p/<slug:slug>/', views.product_detail, name='product_detail'),

    path('musteriler/', views.customer_list, name='customer_list'),
    path('musteriler/yeni/', views.customer_create, name='customer_create'),
    path('musteriler/<int:pk>/duzelt/', views.customer_update, name='customer_update'),
    path('musteriler/<int:pk>/sil/', views.customer_delete, name='customer_delete'),

    path('sifarisler/', views.order_list, name='order_list'),
    path('sifarisler/yeni/', views.order_create, name='order_create'),
    path('sifarisler/<int:pk>/', views.order_detail, name='order_detail'),
    path('sifarisler/<int:pk>/status/', views.order_status_update, name='order_status_update'),

    path('mehsullar/export/excel/', views.product_export_excel, name='product_export_excel'),
    path('mehsullar/export/csv/', views.product_export_csv, name='product_export_csv'),
    path('mehsullar/import/', views.product_import, name='product_import'),
]