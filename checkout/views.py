import json
from django.shortcuts import render, get_object_or_404, redirect, HttpResponse
from menu.models import Menu
from checkout.models import CheckoutOrder, CheckoutItem
from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest, JsonResponse
from decimal import Decimal
from django.middleware.csrf import get_token
from django.contrib.auth.decorators import login_required



razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))



def checkout(request, id):
    preselected_item = get_object_or_404(Menu, id=id)
    all_items = Menu.objects.exclude(id=id)

    if request.method == 'POST':
        ids = request.POST.getlist('item_ids')
        payment_method = request.POST.get('payment_method')
        total_price = Decimal('0.00')
        selected_item = []

        qty_pre = int(request.POST.get(f'quantity_{id}', 1))
        total_price += preselected_item.price * qty_pre
        selected_item.append((preselected_item, qty_pre))

        for item_id in ids:
            quantity = int(request.POST.get(f'quantity_{item_id}', 1))
            menu_item = get_object_or_404(Menu, id=item_id)
            total_price += menu_item.price * quantity
            selected_item.append((menu_item, quantity))
        
        user=request.user if request.user.is_authenticated else None

        if payment_method == 'razorpay':
            amount_paise = int(total_price * 100)

            order = CheckoutOrder.objects.create(
                user=user,
                total_price=total_price,
                payment_method=payment_method,
                is_paid=False
            )

            print("total_price",total_price)
            print("amount_paise",amount_paise)


            for item, qty in selected_item:
                CheckoutItem.objects.create(order=order, menu_item=item, quantity=qty)

            razorpay_order = razorpay_client.order.create(dict(
                amount=amount_paise,
                currency='INR',
                payment_capture='1'
            ))

           
            order.razorpay_order_id = razorpay_order['id']
            order.save()

            context = {
                'razorpay_order': razorpay_order['id'],
                'razorpay_key_id': settings.RAZORPAY_KEY_ID,
                'amount': amount_paise,
                'currency': 'INR',
                'callback_url': '/checkout/payment-success/',
                'user': request.user,
                'csrf_token': get_token(request),
             
            }

            return render(request,'razorpay_payment.html',context)

        else:
            order = CheckoutOrder.objects.create(
                user=request.user,
                total_price=round(total_price, 2),
                payment_method=payment_method,
                is_paid=True
            )
            for menu_item, quantity in selected_item:
                CheckoutItem.objects.create(order=order, menu_item=menu_item, quantity=quantity)
            return redirect("payment_success")

    return render(request, 'checkout.html', {
        'preselected_item': preselected_item,
        'other_items': all_items
    })



import hmac
import hashlib
from django.conf import settings

@csrf_exempt
def payment_success(request):
    if request.method == 'POST':
        print(f"POST request received. Content-Type: {request.content_type}")
        print(f"Request body: {request.body}")
        
        try:
            data = json.loads(request.body.decode('utf-8'))
            print(f"Parsed data: {data}")
            
            razorpay_order_id = data.get('razorpay_order_id')
            razorpay_payment_id = data.get('razorpay_payment_id')
            razorpay_signature = data.get('razorpay_signature')
            
            print(f"Order ID: {razorpay_order_id}")
            print(f"Payment ID: {razorpay_payment_id}")
            
            if not razorpay_order_id:
                return JsonResponse({"status": "error", "message": "Missing order ID"}, status=400)

           
            try:
                order = CheckoutOrder.objects.filter(
                    razorpay_order_id=razorpay_order_id
                ).first()
                
                print(f"Found order: {order}")
                
                if not order:
                    print(f"No order found with razorpay_order_id: {razorpay_order_id}")
                    
                    all_orders = CheckoutOrder.objects.all().order_by('-created_at')[:5]
                    print("Recent orders:")
                    for o in all_orders:
                        print(f"  Order ID: {o.id}, Razorpay Order ID: {o.razorpay_order_id}")
                    return JsonResponse({"status": "error", "message": "Order not found"}, status=404)
                
                order.is_paid = True
                if razorpay_payment_id:
                    order.razorpay_payment_id = razorpay_payment_id
                order.save()
                
                print(f"Order updated successfully: {order.id}")
                return JsonResponse({"status": "success", "message": "Payment confirmed"})
                
            except Exception as e:
                print(f"Error updating order: {e}")
                import traceback
                traceback.print_exc()
                return JsonResponse({"status": "error", "message": "Failed to update order"}, status=500)
                
        except json.JSONDecodeError as e:
            print(f"JSON decode error: {e}")
            return JsonResponse({"status": "error", "message": "Invalid JSON"}, status=400)
        except Exception as e:
            print(f"Payment processing error: {e}")
            import traceback
            traceback.print_exc()
            return JsonResponse({"status": "error", "message": "Payment processing failed"}, status=500)
    
   
    return render(request, 'payment_success.html')

@login_required
def my_orders(request):
    user_orders = CheckoutOrder.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'checkout/my_orders.html', {'orders': user_orders})


