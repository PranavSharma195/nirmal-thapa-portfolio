import json
from datetime import date
from urllib.parse import quote

from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.templatetags.static import static
from django.urls import reverse

from . import content as site


def _mailto(email, subject, body):
    # quote() with safe="" turns spaces into %20, which mailto: links need.
    return f"mailto:{email}?subject={quote(subject, safe='')}&body={quote(body, safe='')}"


def _stats(c, orgs_count, roles_count):
    p = c["person"]
    return [
        {"value": max(0, date.today().year - c["first_year"]), "label": p["years_label"]},
        {"value": len(c["eras"]), "label": p["industries_label"]},
        {"value": orgs_count, "label": p["organisations_label"]},
        {"value": roles_count, "label": p["roles_label"]},
    ]


def index(request):
    c = site.load()
    person = c["person"]

    if c["photo"]:
        v = c["photo"]["version"]
        photo_large = reverse("main:photo", args=["large"]) + f"?v={v}"
        photo_small = reverse("main:photo", args=["small"]) + f"?v={v}"
    else:
        photo_large = static("main/images/nirmal-1200.webp")
        photo_small = static("main/images/nirmal-700.webp")
    photo_abs = request.build_absolute_uri(photo_large)

    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": person["name"],
        "jobTitle": person["role"],
        "worksFor": {"@type": "Organization", "name": person["org"]},
        "email": person["email"],
        "image": photo_abs,
        "sameAs": [person["linkedin"]],
    }

    entries = [e for era in c["eras"] for e in era["entries"]]
    roles = sum(len(e["roles"]) for e in entries)
    org_names = {e["org"] for e in entries}

    context = {
        "person": person,
        "timeline": site.build_timeline(c["eras"]),
        "stats": _stats(c, len(org_names), roles),
        "facts": c["facts"],
        "float_cards": c["float_cards"][:2],
        "marquee_orgs": site.organisations(c["eras"], c["education"]),
        "marquee_skills": c["ticker_skills"],
        "top_skills": c["top_skills"],
        "education": c["education"],
        "certifications": c["certifications"],
        "achievements": c["achievements"],
        "topics": [
            {"label": t["label"], "hint": t["hint"], "icon": t["icon"],
             "href": _mailto(person["email"], t["subject"], t["body"])}
            for t in c["topics"]
        ],
        "mailto_plain": f"mailto:{person['email']}",
        "builder_credit": person["builder_credit"],
        "photo_large": photo_large,
        "photo_small": photo_small,
        "photo_url": photo_abs,
        "schema_json": json.dumps(schema),
    }
    return render(request, "main/index.html", context)


def photo(request, size):
    """Serves the photo uploaded in the admin (kept in the database)."""
    from .models import SiteSettings

    s = SiteSettings.objects.first()
    blob = None
    if s and size in ("large", "small"):
        blob = s.photo_large if size == "large" else s.photo_small
    if not blob:
        raise Http404
    response = HttpResponse(bytes(blob), content_type="image/webp")
    response["Cache-Control"] = "public, max-age=31536000, immutable"  # the ?v= number changes with each upload
    return response
