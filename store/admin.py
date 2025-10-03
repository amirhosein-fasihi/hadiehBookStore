from django.contrib import admin
from .models import Author, Category, Book, Customer, Address, Order, OrderItem, Payment

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    search_fields = ['name']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title','price','stock','category')
    search_fields = ('title','isbn')
    list_filter = ('category',)
    filter_horizontal = ('authors',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('book','price','quantity')
    can_delete = False
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','customer','total','status','created')
    list_filter = ('status','created')
    inlines = [OrderItemInline]

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order','paid','reference')
