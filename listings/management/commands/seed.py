from django.core.management.base import BaseCommand
from listings.models import Listing
import random

class Command(BaseCommand):
    help = "Seed database with sample listings"

    def handle(self, *args, **kwargs):
        sample_data = [
            {
                "title": "Oceanview Apartment",
                "description": "Beautiful seaside apartment with balcony.",
                "location": "Cape Town",
                "price_per_night": 120.00,
                "max_guests": 4,
            },
            {
                "title": "Mountain Cabin",
                "description": "Cozy cabin with fireplace and hiking trails.",
                "location": "Addis Ababa",
                "price_per_night": 85.00,
                "max_guests": 3,
            },
            {
                "title": "City Center Studio",
                "description": "Studio apartment in the heart of the city.",
                "location": "Nairobi",
                "price_per_night": 60.00,
                "max_guests": 2,
            }
        ]

        # Avoid duplicates
        if Listing.objects.exists():
            self.stdout.write(self.style.WARNING("Listings already seeded. Aborting."))
            return

        for item in sample_data:
            Listing.objects.create(**item)

        self.stdout.write(self.style.SUCCESS("Successfully seeded listings data!"))
