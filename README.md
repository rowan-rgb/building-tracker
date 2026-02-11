# Building Tracker (Multi-city)

Simple multi-tenant building registry for cities (city users) with an admin dashboard across cities.

## Features
- City sign-up + login (email/password)
- Per-city building CRUD (name, address, lat/lng, classification, occupants, photo URL)
- City dashboard: map + charts + area filter + CSV export
- Admin dashboard: cross-city view + city filter + chart + map + CSV export

## Tech Stack
- Django (Python)
- SQLite (dev) / Postgres (deploy)
- Leaflet + OpenStreetMap
- Chart.js

## Local setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py createsuperuser
python3 manage.py runserver