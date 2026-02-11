from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CitySignupForm
from django.contrib.auth.decorators import login_required
from .models import Building, City
from .forms import BuildingForm
from django.shortcuts import get_object_or_404
from django.contrib.auth import logout
from django.db.models import Count, Sum


import csv
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def admin_dashboard(request):
    city_name = request.GET.get("city", "").strip()

    all_cities = City.objects.order_by("name")

    buildings_qs = Building.objects.select_related("city").all()
    if city_name:
        buildings_qs = buildings_qs.filter(city__name=city_name)

    total_buildings = buildings_qs.count()
    by_class = list(
        buildings_qs.values("classification").annotate(count=Count("id")).order_by("classification")
    )
    total_occupants = buildings_qs.aggregate(total=Sum("occupants"))["total"] or 0

    by_city = list(
        Building.objects.values("city__name")
        .annotate(count=Count("id"))
        .order_by("city__name")
    )

    return render(request, "core/admin_dashboard.html", {
        "total_buildings": total_buildings,
        "by_city": by_city,
        "buildings": buildings_qs,
        "all_cities": all_cities,
        "selected_city": city_name,
        "by_class": by_class,
        "total_occupants": total_occupants,
    })


def logout_view(request):
    logout(request)
    return redirect("home")

def home(request):
    buildings = None
    if request.user.is_authenticated:
        if request.user.is_staff:
            buildings = Building.objects.select_related("city").all()
        elif request.user.city:
            buildings = Building.objects.filter(city=request.user.city)
    return render(request, "core/home.html", {"buildings": buildings})


def signup(request):
    if request.method == "POST":
        form = CitySignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = CitySignupForm()
    return render(request, "core/signup.html", {"form": form})

def building_list(request):
    buildings = Building.objects.filter(city=request.user.city).order_by("-updated_at")
    return render(request, "core/building_list.html", {"buildings": buildings})

@login_required
def building_create(request):
    if request.user.city is None:
        return redirect("home")

    if request.method == "POST":
        form = BuildingForm(request.POST)
        if form.is_valid():
            building = form.save(commit=False)
            building.city = request.user.city
            building.save()
            return redirect("building_list")
    else:
        form = BuildingForm()

    return render(request, "core/building_form.html", {"form": form, "title": "Add Building"})

def building_edit(request, pk):
    building = get_object_or_404(Building, pk=pk, city=request.user.city)

    if request.method == "POST":
        form = BuildingForm(request.POST, instance=building)
        if form.is_valid():
            form.save()
            return redirect("building_list")
    else:
        form = BuildingForm(instance=building)

    return render(request, "core/building_form.html", {"form": form, "title": "Edit Building"})

def city_dashboard(request):
    buildings = Building.objects.filter(city=request.user.city)

    total_buildings = buildings.count()
    total_occupants = buildings.aggregate(total=Sum("occupants"))["total"] or 0

    by_class = list(
        buildings.values("classification").annotate(count=Count("id")).order_by("classification")
    )

    return render(request, "core/city_dashboard.html", {
        "total_buildings": total_buildings,
        "total_occupants": total_occupants,
        "by_class": by_class,
        "buildings": buildings,
    })

@login_required
def export_city_csv(request):
    buildings = Building.objects.filter(city=request.user.city)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="city_buildings.csv"'

    writer = csv.writer(response)
    writer.writerow([
        "name", "address", "latitude", "longitude",
        "classification", "occupants"
    ])

    for b in buildings:
        writer.writerow([
            b.name,
            b.street_address,
            b.latitude,
            b.longitude,
            b.classification,
            b.occupants,
        ])

    return response

@staff_member_required
def export_all_csv(request):
    city_name = request.GET.get("city", "").strip()

    buildings = Building.objects.select_related("city").all()
    filename = "all_cities_buildings.csv"

    if city_name:
        buildings = buildings.filter(city__name=city_name)
        filename = f"{city_name}_buildings.csv"

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    writer = csv.writer(response)
    writer.writerow([
        "city", "name", "address", "latitude", "longitude",
        "classification", "occupants"
    ])

    for b in buildings:
        writer.writerow([
            b.city.name,
            b.name,
            b.street_address,
            b.latitude,
            b.longitude,
            b.classification,
            b.occupants,
        ])

    return response