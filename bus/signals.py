from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Bus, Seat


@receiver(post_save, sender=Bus)
def create_seats_for_new_bus(sender, instance, created, **kwargs):
    if created:
        # Prevent duplicate seat creation
        if not instance.seats.exists():
            seats = []
            for i in range(1, instance.total_seats + 1):
                seats.append(
                    Seat(
                        bus=instance,
                        seat_number=f"S{i}",
                        is_booked=False
                    )
                )

            Seat.objects.bulk_create(seats)