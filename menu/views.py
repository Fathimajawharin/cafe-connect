from django.shortcuts import render,redirect
from .models import Menu
from django.contrib import messages


# Create your views here.




def add_menu(request):
    if request.method=='POST':
        name=request.POST['name']
        description=request.POST['description']
        price=request.POST['price']
        category=request.POST['category']
        image=request.FILES.get('image')
        is_available = 'is_available' in request.POST

        if not all([name, description, price, category]):
            messages.error(request, "⚠️ All fields except image are required.")
            return redirect('add_menu')
        
        item=Menu.objects.create(name=name,description=description,price=price,category=category,is_available=is_available,image=image)
        return redirect('menu_list')

    return render(request,'add_menu.html')


def menu_list(request):
    menus=Menu.objects.all()
    return render(request,'menu_list.html',{'menus':menus})


def edit_menu(request,id):
    menu=Menu.objects.get(id=id)

    if request.method=='POST':
        menu.name =request.POST['name']
        menu.description =request.POST['description']
        menu.price =request.POST['price']
        menu.category =request.POST['category']
        menu.is_available =request.POST.get('is_available') == 'on'
        if 'image' in request.FILES and request.FILES['image']:
            menu.image = request.FILES['image']
        menu.save()
        return redirect('menu_list')
    return render(request,'edit_menu.html',{'menu':menu})
    

# def home(request):
#     categories = ['BEVERAGES', 'FRIES', 'DESSERT', 'SEAFOODS']
#     categorized_menu = {}

#     for category in categories:
#         categorized_menu[category] = Menu.objects.filter(category=category, is_available=True)

#     return render(request, 'menu/home.html', {
#         'categorized_menu': categorized_menu
#     })


