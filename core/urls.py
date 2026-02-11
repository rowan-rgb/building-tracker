from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect

def go_home(request):
    return redirect("home")

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="core/login.html"), name="login"),

    path("logout/", views.logout_view, name="logout"),

    path("buildings/", views.building_list, name="building_list"),
    path("buildings/new/", views.building_create, name="building_create"),
    path("buildings/<int:pk>/edit/", views.building_edit, name="building_edit"),
    path("dashboard/", views.city_dashboard, name="city_dashboard"),
    path("export/city.csv", views.export_city_csv, name="export_city_csv"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("export/all.csv", views.export_all_csv, name="export_all_csv"),
    path("app/", go_home, name="go_home"),




    

]
