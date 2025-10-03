from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    name = models.CharField('نام نویسنده', max_length=255, db_index=True)
    bio = models.TextField('زندگینامه', blank=True)
    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField('دسته', max_length=150, unique=True)
    slug = models.SlugField(unique=True)
    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField('عنوان', max_length=400, db_index=True)
    subtitle = models.CharField('زیرعنوان', max_length=400, blank=True)
    authors = models.ManyToManyField(Author, related_name='books')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='books')
    isbn = models.CharField('ISBN', max_length=32, blank=True, db_index=True)
    description = models.TextField('توضیحات', blank=True)
    price = models.DecimalField('قیمت (تومان)', max_digits=10, decimal_places=0)
    stock = models.PositiveIntegerField('موجودی', default=0)
    cover = models.ImageField('کاور', upload_to='covers/', null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField('نام مشتری', max_length=255)
    email = models.EmailField('ایمیل', blank=True)
    phone = models.CharField('تلفن', max_length=40, blank=True)
    def __str__(self):
        return self.name

class Address(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='addresses')
    title = models.CharField('عنوان آدرس', max_length=150)
    lines = models.TextField('آدرس کامل')
    postal_code = models.CharField('کد پستی', max_length=20, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.customer} - {self.title}'

class Order(models.Model):
    STATUS = [
        ('pending','در حال بررسی'),
        ('paid','پرداخت شده'),
        ('shipped','ارسال شده'),
        ('cancelled','لغو شده'),
    ]
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    address = models.TextField('آدرس تحویل')
    total = models.DecimalField('جمع کل (تومان)', max_digits=12, decimal_places=0)
    status = models.CharField('وضعیت', max_length=20, choices=STATUS, default='pending')
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'#{self.pk} - {self.customer or "مهمان"}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=10, decimal_places=0)
    quantity = models.PositiveIntegerField(default=1)

class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='payment')
    reference = models.CharField(max_length=255, blank=True)
    paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)
