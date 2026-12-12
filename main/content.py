"""
Loads the page content.

Normally it comes from the database (edited in the admin pages). If the
database is not connected or still empty, the built-in defaults in
data.py are used so the site never goes blank.
"""

import copy
import logging

from . import data

log = logging.getLogger(__name__)


def _from_defaults():
    person = dict(data.PERSON)
    person.update(data.SITE_TEXT)
    person["builder_credit"] = data.BUILDER_CREDIT or ""
    return {
        "person": person,
        "first_year": data.FIRST_YEAR,
        "eras": copy.deepcopy(data.ERAS),
        "facts": data.HERO_FACTS,
        "float_cards": data.FLOAT_CARDS,
        "ticker_skills": data.MARQUEE_SKILLS,
        "top_skills": data.TOP_SKILLS,
        "education": data.EDUCATION,
        "certifications": [{"title": c} for c in data.CERTIFICATIONS],
        "achievements": data.ACHIEVEMENTS,
        "topics": data.CONTACT_TOPICS,
        "photo": None,
    }


def _from_database():
    from .models import (Achievement, Certification, ContactTopic, Education, Era, FloatCard,
                         HeroFact, Position, SiteSettings, TickerSkill, TopSkill)

    s = SiteSettings.objects.first()
    if s is None:
        return None

    person = {
        "name": s.name, "first_name": s.first_name, "last_name": s.last_name,
        "role": s.role, "org": s.org, "email": s.email, "linkedin": s.linkedin,
        "photo_alt": s.photo_alt, "intro": s.intro, "meta_description": s.meta_description,
        "career_heading": s.career_heading, "profile_heading": s.profile_heading,
        "achievements_heading": s.achievements_heading,
        "contact_heading": s.contact_heading, "contact_lead": s.contact_lead,
        "years_label": s.years_label, "industries_label": s.industries_label,
        "organisations_label": s.organisations_label, "roles_label": s.roles_label,
        "builder_credit": s.builder_credit,
    }

    positions = {}
    for p in Position.objects.select_related("era").prefetch_related("roles"):
        positions.setdefault(p.era_id, []).append({
            "org": p.organisation, "dates": p.dates, "current": p.current,
            "roles": [{"title": r.title, "dates": r.dates, "points": r.bullet_list()} for r in p.roles.all()],
        })
    eras = [
        {"name": e.name, "years": e.years, "gloss": e.gloss, "entries": positions[e.id]}
        for e in Era.objects.all() if e.id in positions
    ]

    photo = None
    if s.photo_large and s.photo_small and s.photo_updated:
        photo = {"version": int(s.photo_updated.timestamp())}

    def rows(model, fields):
        return [{f: getattr(o, f) for f in fields} for o in model.objects.all()]

    return {
        "person": person,
        "first_year": s.first_year,
        "eras": eras,
        "facts": rows(HeroFact, ["icon", "title", "meta"]),
        "float_cards": rows(FloatCard, ["icon", "title", "meta"]),
        "ticker_skills": [o.name for o in TickerSkill.objects.all()],
        "top_skills": rows(TopSkill, ["name", "icon"]),
        "education": rows(Education, ["degree", "field", "school", "years"]),
        "certifications": rows(Certification, ["title"]),
        "achievements": rows(Achievement, ["title", "year", "issuer", "description"]),
        "topics": rows(ContactTopic, ["label", "hint", "icon", "subject", "body"]),
        "photo": photo,
    }


def load():
    try:
        content = _from_database()
    except Exception as exc:  # no database connected yet, or tables not created yet
        log.warning("Database content unavailable (%s), showing built-in defaults.", type(exc).__name__)
        content = None
    return content or _from_defaults()


def build_timeline(eras):
    """Flatten the chapters into a list the timeline template can walk through."""
    items, n = [], 0
    for era in eras:
        items.append({"kind": "era", "era": era})
        for entry in era["entries"]:
            entry = dict(entry)
            entry["roles"] = [{**r, "dates": r.get("dates", "")} for r in entry["roles"]]
            items.append({"kind": "entry", "entry": entry, "side": "left" if n % 2 == 0 else "right"})
            n += 1
    return items


def organisations(eras, education):
    """Every organisation worked at or studied at, once each, in order."""
    seen = []
    for era in eras:
        for entry in era["entries"]:
            if entry["org"] not in seen:
                seen.append(entry["org"])
    for e in education:
        if e["school"] and e["school"] not in seen:
            seen.append(e["school"])
    return seen
