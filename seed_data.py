import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tshwane_connect.settings')
django.setup()

from reports.models import Issue

if dict(Issue.objects.aggregate(django.db.models.Count('id')))['id__count'] == 0:
    Issue.objects.bulk_create([
        Issue(category='Water', status='Reported', street_address='123 Main St', suburb='Pretoria Central', description='There is a major pipe burst flooding the street, water is being wasted.'),
        Issue(category='Electricity', status='In Progress', street_address='45 Oak Ave', suburb='Centurion', description='Streetlights have been off for 3 days. Mamelodi power station seems affected.'),
        Issue(category='Road', status='Fixed', street_address='Near Station', suburb='Hatfield', description='Massive pothole causing traffic, multiple cars damaged already.'),
        Issue(category='Waste', status='Reported', street_address='Corner 5th', suburb='Mamelodi', description='Illegal dumping site growing rapidly near the school.'),
    ])
    print("Seed data created successfully!")
else:
    print("Data already exists in the database.")
