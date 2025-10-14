from django.urls import path, include
from . import views
from rest_framework import routers 

router=routers.DefaultRouter()
router.register('address',views.CustomerAddressViewSet)
router.register('productrating',views.ProductRatingViewSet)

urlpatterns = [
    path('vendors/', views.VendorList.as_view(), name='vendor-list'),
    path('vendor/<int:pk>/', views.VendorDetail.as_view(), name='vendor-detail'),

    path('products/', views.ProductList.as_view(), name='product-list'),
    path('product/<int:pk>/', views.ProductDetail.as_view(), name='product-detail'),

     path('customers/', views.CustomerList.as_view(), name='customer-list'),
    path('customer/<int:pk>/', views.CustomerDetail.as_view(), name='customer-detail'),

    path('orders/', views.OrderList.as_view(), name='order-list'),
    path('order/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),

    path('order-items/', views.OrderItemList.as_view(), name='orderitem-list'),
    path('order-item/<int:pk>/', views.OrderItemDetail.as_view(), name='orderitem-detail'),

    path('categories/', views.CategoryList.as_view(), name='category-list'),
    path('categories/<int:pk>/', views.CategoryDetail.as_view(), name='category-detail'),

    path('subcategories/', views.SubCategoryList.as_view(), name='subcategory-list'),
    path('subcategories/<int:pk>/', views.SubCategoryDetail.as_view(), name='subcategory-detail'),

     path('', include(router.urls)),
]

