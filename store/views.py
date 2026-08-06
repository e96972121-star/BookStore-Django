from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Cart


def catalog(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product.html', {'product': product})
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')

def add_to_cart(request, id):

    product = Product.objects.get(id=id)

    cart_item, created = Cart.objects.get_or_create(
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


from .models import Product, Cart


def cart(request):

    items = Cart.objects.all()

    total = sum(
        item.total_price()
        for item in items
    )

    return render(
        request,
        'cart.html',
        {
            'items': items,
            'total': total
        }
    )
def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()

    return redirect('cart')
def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()

    return redirect('cart')
def add_quantity(request, id):
    item = get_object_or_404(Cart, id=id)
    item.quantity += 1
    item.save()

    return redirect('cart')


def remove_quantity(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')
def add_quantity(request, id):
    item = get_object_or_404(Cart, id=id)
    item.quantity += 1
    item.save()

    return redirect('cart')


def remove_quantity(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')
def add_quantity(request, id):
    item = get_object_or_404(Cart, id=id)
    item.quantity += 1
    item.save()

    return redirect('cart')


def remove_quantity(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')
def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()

    return redirect('cart')
def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()
    return redirect('cart')
from django.shortcuts import render, redirect
from .models import Order


def checkout(request):

    if request.method == "POST":

        name = request.POST['name']
        phone = request.POST['phone']
        email = request.POST['email']
        address = request.POST['address']


        Order.objects.create(
            name=name,
            phone=phone,
            email=email,
            address=address
        )

        return render(
            request,
            'success.html'
        )


    return render(
        request,
        'checkout.html'
    )
def remove_from_cart(request, id):

    item = Cart.objects.get(id=id)

    item.delete()

    return redirect('cart')
def add_to_cart(request, id):

    product = Product.objects.get(id=id)

    cart_item, created = Cart.objects.get_or_create(
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')
def increase_quantity(request, id):

    item = Cart.objects.get(id=id)

    item.quantity += 1
    item.save()

    return redirect('cart')



def decrease_quantity(request, id):

    item = Cart.objects.get(id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')