from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Reservation
from django.contrib import messages
from accounts.models import StaffModel

@login_required
def make_reservation(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')
        guests = request.POST.get('number_of_people')
        request_note = request.POST.get('special_request')

        Reservation.objects.create(
            user=request.user,
            date=date,
            time=time,
            number_of_people=guests,
            special_request=request_note
        )
        messages.success(request, "✅ Reservation submitted.")
        return redirect('my_reservations')

    return render(request, 'make_reservation.html')

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).order_by('-date')
    return render(request, 'my_reservations.html', {'reservations': reservations})

@login_required
def cancel_reservation(request, id):
    reservation = get_object_or_404(Reservation, id=id, user=request.user)
    reservation.status = 'cancelled'
    reservation.save()
    messages.info(request, "❌ Reservation cancelled.")
    return redirect('my_reservations')

@login_required
def all_reservations(request): 
    
    if request.method=='POST':
        id=request.POST.get('reservation_id')
        status=request.POST.get('status')

        reservation=get_object_or_404(Reservation,id=id)
        reservation.status = status
        reservation.save()

    reservations = Reservation.objects.all().order_by('-date')
    status_choices = dict(Reservation._meta.get_field('status').choices)
    return render(request, 'all_reservations.html', {'reservations': reservations,'status_choices':status_choices})
