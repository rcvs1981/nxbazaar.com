from django.contrib import admin
from .models import Vendor, Category, SubCategory, Product, Customer, Order, OrderItems, CustomerAddress, ProductRating

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ("user", "address")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'detail')

@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'detail')
    list_filter = ('category',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "vendor", "category", "subcategory", "price", "detail")

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'mobile')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'order_time')

@admin.register(OrderItems)
class OrderItemsAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'product')

admin.site.register(CustomerAddress) 

admin.site.register(ProductRating)    


