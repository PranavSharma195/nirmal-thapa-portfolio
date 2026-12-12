import json
from datetime import date
from urllib.parse import quote

from django.shortcuts import render
from django.templatetags.static import static

from . import data


def _mailto(subject, body):
    # quote() with safe="" turns spaces into %20, which mailto: links need.
    return f"mailto:{data.PERSON['email']}?subject={quote(subject, safe='')}&body={quote(body, safe='')}"


def _stats():
    entries = [e for era in data.ERAS for e in era["entries"]]
    roles = sum(len(e["roles"]) for e in entries)
    orgs = len({e["org"] for e in entries})
    return [
        {"value": date.today().year - data.FIRST_YEAR, "label": "Years since his first role"},
        {"value": len(data.ERAS), "label": "Industries"},
        {"value": orgs, "label": "Organisations"},
        {"value": roles, "label": "Roles held"},
    ]


def index(request):
    person = data.PERSON
    photo = request.build_absolute_uri(static("main/images/nirmal-1200.webp"))

    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": person["name"],
        "jobTitle": person["role"],
        "worksFor": {"@type": "CollegeOrUniversity", "name": person["org"]},
        "email": person["email"],
        "image": photo,
        "sameAs": [person["linkedin"]],
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "London Metropolitan University"},
    }

    orgs = data.organisations()
    context = {
        "person": person,
        "timeline": data.build_timeline(),
        "stats": _stats(),
        "facts": data.HERO_FACTS,
        "float_cards": data.FLOAT_CARDS,
        "marquee_orgs": orgs,
        "marquee_skills": data.MARQUEE_SKILLS,
        "top_skills": data.TOP_SKILLS,
        "education": data.EDUCATION,
        "certifications": data.CERTIFICATIONS,
        "topics": [
            {"label": t["label"], "hint": t["hint"], "icon": t["icon"], "href": _mailto(t["subject"], t["body"])}
            for t in data.CONTACT_TOPICS
        ],
        "mailto_plain": f"mailto:{person['email']}",
        "builder_credit": data.BUILDER_CREDIT,
        "photo_url": photo,
        "schema_json": json.dumps(schema),
    }
    return render(request, "main/index.html", context)
