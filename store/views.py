from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import DetailView, ListView, TemplateView
from .models import Book, Order, OrderItem, Customer, Payment
from django.contrib import messages
from django.db import transaction
from django.contrib.auth.mixins import UserPassesTestMixin
from django.utils import timezone

def _get_cart(session):
    return session.setdefault('cart', {})

class HomeView(ListView):
    model = Book
    template_name = 'store/home.html'
    context_object_name = 'books'
    paginate_by = 20
    def get_queryset(self):
        return Book.objects.select_related('category').prefetch_related('authors').order_by('-created')

class BookDetailView(DetailView):
    model = Book
    template_name = 'store/book_detail.html'
    context_object_name = 'book'

def add_to_cart(request, pk):
    book = get_object_or_404(Book, pk=pk)
    cart = _get_cart(request.session)
    item = cart.get(str(pk), {'qty':0, 'price': int(book.price)})
    item['qty'] = item.get('qty',0) + 1
    cart[str(pk)] = item
    request.session.modified = True
    messages.success(request, 'Added to cart.')
    return redirect('store:cart')

class CartView(TemplateView):
    template_name = 'store/cart.html'
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cart = _get_cart(self.request.session)
        items = []
        total = 0
        for pk, data in cart.items():
            try:
                book = Book.objects.get(pk=int(pk))
            except Book.DoesNotExist:
                continue
            qty = data.get('qty',0)
            price = int(data.get('price', book.price))
            items.append({'book':book,'qty':qty,'price':price,'subtotal':price*qty})
            total += price*qty
        ctx['items'] = items
        ctx['total'] = total
        return ctx

class CheckoutView(View):
    def get(self, request):
        cart = _get_cart(request.session)
        if not cart:
            messages.info(request, 'Cart is empty.')
            return redirect('store:home')
        return render(request, 'store/checkout.html', {'cart':cart})

    @transaction.atomic
    def post(self, request):
        cart = _get_cart(request.session)
        if not cart:
            messages.error(request, 'Cart is empty.')
            return redirect('store:home')
        name = request.POST.get('name','Guest')
        phone = request.POST.get('phone','')
        address = request.POST.get('address','')
        customer, _ = Customer.objects.get_or_create(name=name, defaults={'phone':phone})
        total = 0
        order = Order.objects.create(customer=customer, address=address, total=0)
        for pk, data in cart.items():
            book = get_object_or_404(Book, pk=int(pk))
            qty = int(data.get('qty',1))
            price = int(data.get('price', book.price))
            if book.stock < qty:
                transaction.set_rollback(True)
                messages.error(request, f'Insufficient stock for {book.title}.')
                return redirect('store:cart')
            OrderItem.objects.create(order=order, book=book, price=price, quantity=qty)
            book.stock -= qty
            book.save()
            total += price*qty
        order.total = total
        order.save()
        Payment.objects.create(order=order, paid=False)
        request.session['cart'] = {}
        messages.success(request, 'Order placed. Continue to payment.')
        return redirect('store:order_detail', pk=order.pk)

class OrderDetailView(DetailView):
    model = Order
    template_name = 'store/order_detail.html'
    context_object_name = 'order'

class DashboardView(UserPassesTestMixin, TemplateView):
    template_name = 'store/dashboard.html'
    def test_func(self):
        return self.request.user.is_staff

from django.http import HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def mock_pay(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    payment = getattr(order,'payment',None)
    if payment:
        payment.paid = True
        payment.reference = f'MOCK-{order.pk}-{int(timezone.now().timestamp())}'
        payment.paid_at = timezone.now()
        payment.save()
    order.status = 'paid'
    order.save()
    messages.success(request, 'Payment simulated — marked paid.')
    return redirect('store:order_detail', pk=order.pk)
