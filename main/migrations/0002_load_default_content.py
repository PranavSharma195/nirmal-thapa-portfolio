"""Fills the empty database with the portfolio's starting content (only if it is empty)."""

from django.db import migrations

from main import data


def load(apps, schema_editor):
    S = apps.get_model("main", "SiteSettings")
    if S.objects.exists():
        return
    S.objects.create()  # every field has the default wording from data.py

    Era, Position, Role = apps.get_model("main", "Era"), apps.get_model("main", "Position"), apps.get_model("main", "Role")
    for i, era in enumerate(data.ERAS, start=1):
        e = Era.objects.create(name=era["name"], years=era["years"], gloss=era["gloss"], order=i * 10)
        for j, entry in enumerate(era["entries"], start=1):
            p = Position.objects.create(era=e, organisation=entry["org"], dates=entry["dates"],
                                        current=entry.get("current", False), order=j * 10)
            for k, role in enumerate(entry["roles"], start=1):
                Role.objects.create(position=p, title=role["title"], dates=role.get("dates", ""),
                                    points="\n".join(role.get("points", [])), order=k * 10)

    def fill(model_name, rows):
        M = apps.get_model("main", model_name)
        for i, row in enumerate(rows, start=1):
            M.objects.create(order=i * 10, **row)

    fill("HeroFact", data.HERO_FACTS)
    fill("FloatCard", data.FLOAT_CARDS)
    fill("TickerSkill", [{"name": n} for n in data.MARQUEE_SKILLS])
    fill("TopSkill", data.TOP_SKILLS)
    fill("Education", [{"degree": e["degree"], "field": e["field"], "school": e["school"], "years": e["years"]} for e in data.EDUCATION])
    fill("Certification", [{"title": c} for c in data.CERTIFICATIONS])
    fill("ContactTopic", data.CONTACT_TOPICS)


class Migration(migrations.Migration):
    dependencies = [("main", "0001_initial")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
