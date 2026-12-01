from django import forms
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _

from .models import Comment, Country, Plant

ARABIC_INPUT = {"lang": "ar", "dir": "rtl"}


class CountryChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, country):
        return country.local_name


class CountryCheckboxField(forms.ModelMultipleChoiceField):
    """Each checkbox shows the country's flag next to its name."""

    def label_from_instance(self, country):
        return format_html('<img class="flag" src="{}" alt=""> {}', country.flag.url, country.local_name)


class PlantForm(forms.ModelForm):
    class Meta:
        model = Plant
        fields = [
            "name",
            "name_ar",
            "category",
            "about",
            "about_ar",
            "used_for",
            "used_for_ar",
            "image",
            "is_edible",
            "countries",
        ]
        field_classes = {"countries": CountryCheckboxField}
        labels = {
            "name": _("Name"),
            "name_ar": _("Name in Arabic"),
            "category": _("Category"),
            "about": _("About"),
            "about_ar": _("About, in Arabic"),
            "used_for": _("Used for"),
            "used_for_ar": _("Used for, in Arabic"),
            "image": _("Image"),
            "is_edible": _("Edible"),
            "countries": _("Native to"),
        }
        help_texts = {
            field: _("Optional. Shown when the site is in Arabic.")
            for field in ("name_ar", "about_ar", "used_for_ar")
        }
        widgets = {
            "name": forms.TextInput(attrs={"dir": "auto"}),
            "name_ar": forms.TextInput(attrs=ARABIC_INPUT),
            "about": forms.Textarea(attrs={"rows": 4, "dir": "auto"}),
            "about_ar": forms.Textarea(attrs={"rows": 4, **ARABIC_INPUT}),
            "used_for": forms.Textarea(attrs={"rows": 3, "dir": "auto"}),
            "used_for_ar": forms.Textarea(attrs={"rows": 3, **ARABIC_INPUT}),
            "countries": forms.CheckboxSelectMultiple(attrs={"class": "country-picker"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["countries"].queryset = Country.objects.in_local_order()


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["full_name", "content"]
        labels = {"full_name": _("Full name"), "content": _("Comment")}
        widgets = {
            "full_name": forms.TextInput(attrs={"dir": "auto"}),
            "content": forms.Textarea(attrs={"rows": 4, "dir": "auto"}),
        }


class PlantFilterForm(forms.Form):
    category = forms.ChoiceField(
        label=_("Category"),
        choices=[("", _("All categories")), *Plant.Category.choices],
        required=False,
    )
    is_edible = forms.TypedChoiceField(
        label=_("Edibility"),
        choices=[("", _("Any")), ("true", _("Edible")), ("false", _("Not edible"))],
        coerce=lambda value: value == "true",
        empty_value=None,
        required=False,
    )
    country = CountryChoiceField(
        label=_("Native to"),
        queryset=Country.objects.none(),
        empty_label=_("All countries"),
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["country"].queryset = Country.objects.in_local_order()
