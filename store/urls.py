from django.urls import path
from . import views

app_name = 'store'
urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('cart/', views.CartView.as_view(), name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('order/<int:pk>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('pay/<int:order_id>/', views.mock_pay, name='mock_pay'),
]
