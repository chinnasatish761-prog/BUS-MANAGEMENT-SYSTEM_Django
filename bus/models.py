from django.db import models
import datetime


class Bus(models.Model):

    name = models.CharField(max_length=100)
    number = models.CharField(max_length=20, unique=True)

    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    date = models.DateField(default=datetime.date.today)
    time = models.TimeField(default=datetime.time(10, 0))

    price = models.DecimalField(max_digits=8, decimal_places=2)
    total_seats = models.PositiveIntegerField(default=40)

    # Available seats count
    @property
    def available_seats(self):
        return self.seats.filter(is_booked=False).count()

    def __str__(self):
        return f"{self.name} ({self.number}) - {self.source} → {self.destination}"


class Seat(models.Model):

    bus = models.ForeignKey(
        Bus,
        on_delete=models.CASCADE,
        related_name="seats"
    )

    seat_number = models.CharField(max_length=5)
    is_booked = models.BooleanField(default=False)

    class Meta:
        unique_together = ('bus', 'seat_number')
        ordering = ['id']   # correct seat order

    def __str__(self):
        return f"{self.bus.name} - Seat {self.seat_number}"