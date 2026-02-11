from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, City
from django.contrib.auth.decorators import login_required
from .models import Building

class CitySignupForm(UserCreationForm):
    city_name = forms.CharField(max_length=200, label="City name")

    class Meta:
        model = User
        fields = ("username", "email", "city_name", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = "city"
        city = City.objects.create(name=self.cleaned_data["city_name"])
        user.city = city
        if commit:
            user.save()
        return user
    
from .models import Building

class BuildingForm(forms.ModelForm):
    class Meta:
        model = Building
        exclude = ("city",)
        
def building_list(request):
    buildings = Building.objects.filter(city=request.user.city).order_by("-updated_at")
    return render(request, "core/building_list.html", {"buildings": buildings})