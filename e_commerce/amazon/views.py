from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Product, Cart, User
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required

#function based home view
def home(request):
    context={
        'products': Product.objects.all()
    }
    return render (request, 'amazon/home.html', context)

#class based home view
class ProductListView(ListView):
    model=Product
    template_name='amazon/home.html'
    context_object_name= 'products'

#product detail class based view
class ProductDetailView(DetailView):
    model = Product

#product create(uploading a new product) class based view
class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    fields=['title', 'description', 'price', 'origin','image']
    success_url= reverse_lazy('amazon-home')


#telling that the product is posted by the user which has logged in
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
    
class ProductUpdateView(LoginRequiredMixin,UserPassesTestMixin, UpdateView):
    model = Product
    fields=['title', 'description', 'price', 'origin','image']
    success_url= reverse_lazy('amazon-home')

    def form_valid(self, form):
        form.instance.owner= self.request.user
        return super().form_valid(form)
    def test_func(self):
        product= self.get_object()
        if self.request.user == product.owner:
            return True
        return False
    
class ProductDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Product
    success_url= reverse_lazy('amazon-home')

    def test_func(self):
        product= self.get_object()
        if self.request.user == product.owner:
            return True
        return False

def cart(request):
    cart_items= Cart.objects.all()
    total_price= sum(item.item.price * item.quantity for item in cart_items)
    context={
        "cart_items":cart_items,
        "total_price": total_price,
    }
    return render (request, 'amazon/cart.html', context)


@login_required
def add_to_cart(request, pk):
    product=get_object_or_404(Product, pk=pk)
    cart_item, created= Cart.objects.get_or_create(item=product)
    if not created:
        cart_item.quantity+=1
        cart_item.save()
        messages.success(request, f"{product.title} has been added to your cart")
        return redirect('amazon-cart')
    return render(request, 'amazon/home.html', {"product":product})

def remove_from_cart(request, pk):
    product= get_object_or_404(Product, pk=pk)
    cart_item, deleted= Cart.objects.get_or_create(item=product)
    product.delete()
    messages.success(request, f"{product.title} has been removed from your cart")
    return redirect('amazon-cart')



# Create your views here.
