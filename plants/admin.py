from django.contrib import admin

from .models import Country, Plant


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ["name", "name_ar"]
    search_fields = ["name", "name_ar"]


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "is_edible"]
    list_filter = ["category", "is_edible", "countries"]
    search_fields = ["name", "name_ar"]
    filter_horizontal = ["countries"]
