from django.urls import path
from . import views
from .views import ProductListView, ProductDetailView, ProductCreateView, ProductUpdateView, ProductDeleteView

urlpatterns=[
    path('', ProductListView.as_view(), name='amazon-home'),
    path('product/<int:pk>/', ProductDetailView.as_view() , name='amazon-product'),
    path('product/new/', ProductCreateView.as_view() , name='amazon-new-product'),
    path('cart/', views.cart, name='amazon-cart'),
    path('add_to_cart/<int:pk>/', views.add_to_cart, name='amazon-add-to-cart'),
    path('product/<int:pk>/update/', ProductUpdateView.as_view() , name='amazon-product-update'),
    path('product/<int:pk>/delete/', ProductDeleteView.as_view() , name='amazon-product-delete'),
    path('cart/remove/<int:pk>/', views.remove_from_cart , name='amazon-remove-from-cart'),
    
]