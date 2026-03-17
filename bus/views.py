from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Bus, Seat


# HOME PAGE
def home(request):
    if not request.user.is_authenticated:
        return redirect('login')

    buses = Bus.objects.all()

    return render(request, 'home.html', {
        'buses': buses
    })


# SEARCH BUS
def search_bus(request):

    buses = None

    if request.method == "POST":

        source = request.POST.get("source")
        destination = request.POST.get("destination")
        date = request.POST.get("date")

        buses = Bus.objects.filter(
            source__icontains=source,
            destination__icontains=destination,
            date=date
        )

    return render(request, "search.html", {"buses": buses})


# BOOK BUS PAGE
def book_bus(request, bus_id):

    bus = get_object_or_404(Bus, id=bus_id)
    seats = Seat.objects.filter(bus=bus).order_by("id")

    return render(request, "booking.html", {
        "bus": bus,
        "seats": seats
    })


# CONFIRM BOOKING + TICKET PAGE
def confirm_booking(request, bus_id):

    if not request.user.is_authenticated:
        return redirect('login')

    bus = get_object_or_404(Bus, id=bus_id)

    if request.method == "POST":

        seat_numbers = request.POST.getlist("seats")
        payment_method = request.POST.get("payment_method")

        booked_seats = []

        for seat_number in seat_numbers:

            seat = Seat.objects.filter(
                bus=bus,
                seat_number=seat_number,
                is_booked=False
            ).first()

            if seat:
                seat.is_booked = True
                seat.save()
                booked_seats.append(seat_number)

        if not booked_seats:
            messages.error(request, "Selected seats already booked.")
            return redirect('home')

        from decimal import Decimal
        base_price = len(booked_seats) * bus.price
        gst = base_price * Decimal('0.135')
        total = base_price + gst

        return render(request, "ticket.html", {
            "bus": bus,
            "seats": booked_seats,
            "payment": payment_method,
            "base": base_price,
            "gst": round(gst, 2),
            "total": round(total, 2)
        })


# REGISTER
def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "register.html")


# LOGIN
def user_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")

        else:
            messages.error(request, "Invalid login details")

    return render(request, "login.html")


# LOGOUT
def user_logout(request):

    logout(request)

    return redirect("login")