from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from .forms import ProductForm  # Исправлен импорт формы


def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    selected_category = request.GET.get("category")
    query = request.GET.get("q", "").strip()

    if selected_category:
        products = products.filter(category_id=selected_category)

    if query:
        products = products.filter(name__icontains=query)  # Исправлено: __icontains (два подчеркивания)
       
    context = {
        "products": products,
        "categories": categories,  # Добавлено, так как categories загружались, но не передавались в контекст
        "selected_category": selected_category,
    }

    return render(request, 'my_shop/product_list.html', context)


def product_detail(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        available=True,
    )

    return render(request, 'my_shop/product_detail.html', {"product": product})


def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)  # Добавлено request.FILES (обычно нужно для картинок товаров)

        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()  # Исправлен регистр: ProductForm вместо Productform

    return render(request, "shop/product_form.html", {
        "form": form,
        "page_title": "Mahsulot qo'shish",
        "button_text": "Saqlash",  # Заполнено значение для кнопки
    })

def home(request):
    context = {
        "title": "Main"
    }
    return render(request, "my_shop/home.html", context)

def about(request):
    context = {
        "title": "About"
    }
    return render(request, "my_shop/about.html", context)

def contact(request):  
    context = {
        "phone": "+998 99 999 99 99"
    }
    return render(request, "my_shop/contact.html", context)
