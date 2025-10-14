from rest_framework import generics, permissions, pagination, viewsets
from . import models
from .serializers import (
    VendorSerializer, VendorDetailSerializer,
    ProductSerializer, ProductDetailSerializer,
    CustomerSerializer, CustomerDetailSerializer,
     OrderSerializer,  OrderDetailSerializer,
     OrderItemSerializer, OrderItemDetailSerializer,
     CategorySerializer, CategoryDetailSerializer,
     SubCategorySerializer, SubCategoryDetailSerializer,
     CustomerAddressSerializer, ProductRatingSerializer
)

from .pagination import CustomPagination
# ---------------- Vendor Views ----------------
class VendorList(generics.ListCreateAPIView):
    queryset = models.Vendor.objects.all()
    serializer_class = VendorSerializer
   


class VendorDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Vendor.objects.all()
    serializer_class = VendorDetailSerializer
   


# ---------------- Product Views ----------------
class ProductList(generics.ListCreateAPIView):
    queryset = models.Product.objects.all()
    serializer_class = ProductSerializer 
    pagination_class = CustomPagination 

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Product.objects.all()
    serializer_class = ProductDetailSerializer
    # permission_classes = [permissions.IsAuthenticated]



class CustomerList(generics.ListCreateAPIView):
    queryset = models. Customer.objects.all()
    serializer_class = CustomerSerializer



class CustomerDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models. Customer.objects.all()
    serializer_class = CustomerDetailSerializer



class OrderList(generics.ListAPIView):
    #queryset = models.Order.objects.all()
    serializer_class = OrderSerializer

def get_queryset(self):
     order_id=self.kwargs['pk']
     order=models.Order.objects.get(id=order_id)
     order_items= models.OrderItems.objects.filter(order=order)
     return order_items


class OrderDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models. Order.objects.all()
    serializer_class = OrderDetailSerializer



class OrderItemList(generics.ListCreateAPIView):
    queryset = models.OrderItems.objects.all()
    serializer_class = OrderItemSerializer



class OrderItemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.OrderItems.objects.all()
    serializer_class = OrderItemDetailSerializer

class CategoryList(generics.ListCreateAPIView):
    queryset = models.Category.objects.all()
    serializer_class = CategorySerializer



class CategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Category.objects.all()
    serializer_class = CategoryDetailSerializer



class SubCategoryList(generics.ListCreateAPIView):
    queryset = models.SubCategory.objects.all()
    serializer_class = SubCategorySerializer



class SubCategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.SubCategory.objects.all()
    serializer_class = SubCategoryDetailSerializer


class CustomerAddressViewSet(viewsets.ModelViewSet):
    queryset = models.CustomerAddress.objects.all()
    serializer_class = CustomerAddressSerializer

class ProductRatingViewSet(viewsets.ModelViewSet):
    queryset = models.ProductRating.objects.all()
    serializer_class = ProductRatingSerializer
