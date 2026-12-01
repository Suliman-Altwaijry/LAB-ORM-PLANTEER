from django.db import migrations

# code: (English name, Arabic name). Flags live in media/flags/<code>.png.
COUNTRIES = {
    "sa": ("Saudi Arabia", "السعودية"),
    "kw": ("Kuwait", "الكويت"),
    "iq": ("Iraq", "العراق"),
    "bh": ("Bahrain", "البحرين"),
    "qa": ("Qatar", "قطر"),
    "om": ("Oman", "عُمان"),
    "ye": ("Yemen", "اليمن"),
    "jo": ("Jordan", "الأردن"),
    "sy": ("Syria", "سوريا"),
    "eg": ("Egypt", "مصر"),
    "sd": ("Sudan", "السودان"),
    "et": ("Ethiopia", "إثيوبيا"),
    "ma": ("Morocco", "المغرب"),
    "es": ("Spain", "إسبانيا"),
    "fr": ("France", "فرنسا"),
    "it": ("Italy", "إيطاليا"),
    "gr": ("Greece", "اليونان"),
    "ch": ("Switzerland", "سويسرا"),
    "tr": ("Türkiye", "تركيا"),
    "af": ("Afghanistan", "أفغانستان"),
    "pk": ("Pakistan", "باكستان"),
    "in": ("India", "الهند"),
    "cn": ("China", "الصين"),
    "id": ("Indonesia", "إندونيسيا"),
    "ph": ("Philippines", "الفلبين"),
    "ng": ("Nigeria", "نيجيريا"),
    "cd": ("DR Congo", "الكونغو الديمقراطية"),
    "pf": ("French Polynesia", "بولينيزيا الفرنسية"),
}

# Native range of each starter plant, matched by its sample image. For crops bred by people
# (orange, lettuce, strawberry, broccoli, carrot) this is where they were first developed.
# Calendula has no entry: its wild origin is unknown.
NATIVE_TO = {
    "samples/snake-plant.webp": ["ng", "cd"],
    "samples/orchid.webp": ["id", "ph"],
    "samples/rosemary.webp": ["es", "it", "gr", "ma"],
    "samples/basil.webp": ["in"],
    "samples/golden-chain.webp": ["fr", "ch", "it"],
    "samples/orange.webp": ["cn"],
    "samples/romaine.webp": ["eg"],
    "samples/pothos.webp": ["pf"],
    "samples/strawberry.webp": ["fr"],
    "samples/broccoli.webp": ["it"],
    "samples/lavender.webp": ["es", "fr", "it"],
    "samples/pomegranate.webp": ["tr", "af", "pk", "in"],
    "samples/carrot.webp": ["af"],
    "samples/samr.webp": ["sa", "ye", "om", "eg", "sd", "jo"],
    "samples/ghaf.webp": ["sa", "om", "ye", "pk", "in"],
    "samples/fringed-lavender.webp": ["sa", "ye", "es", "ma", "et"],
    "samples/doum.webp": ["sa", "eg", "sd", "ye"],
    "samples/hummayd.webp": ["sa", "kw", "iq", "jo", "eg"],
    "samples/arfaj.webp": ["sa", "kw", "iq", "bh", "qa"],
    "samples/sidr.webp": ["sa", "ye", "om", "jo", "eg", "sd", "iq", "sy"],
}


def add_native_countries(apps, schema_editor):
    alias = schema_editor.connection.alias
    Country = apps.get_model("plants", "Country")
    Plant = apps.get_model("plants", "Plant")

    countries = {}
    for code, (name, name_ar) in COUNTRIES.items():
        countries[code], _ = Country.objects.using(alias).get_or_create(
            name=name, defaults={"name_ar": name_ar, "flag": f"flags/{code}.png"}
        )

    for image, codes in NATIVE_TO.items():
        for plant in Plant.objects.using(alias).filter(image=image):
            plant.countries.add(*(countries[code] for code in codes))


class Migration(migrations.Migration):
    dependencies = [("plants", "0006_countries")]
    operations = [migrations.RunPython(add_native_countries, migrations.RunPython.noop)]
