"""
Everything that appears on the site is stored here, so it can be edited
from the admin pages without touching any code.
"""

from django.db import models

from . import data

ICONS = [
    ("cap", "Graduation cap"),
    ("book", "Book"),
    ("briefcase", "Briefcase"),
    ("compass", "Compass"),
    ("users", "People"),
    ("chart", "Chart"),
    ("check", "Tick"),
    ("link", "Link"),
    ("spark", "Spark"),
    ("mail", "Envelope"),
]


class Ordered(models.Model):
    order = models.PositiveIntegerField(
        "Position", default=0, db_index=True,
        help_text="Smaller numbers appear first. Use 10, 20, 30 so you can slot new items in between.",
    )

    class Meta:
        abstract = True
        ordering = ["order", "id"]


class SiteSettings(models.Model):
    """One row only: the person's details and the headings on the page."""

    name = models.CharField("Full name", max_length=80, default=data.PERSON["name"])
    first_name = models.CharField("Big heading, first line", max_length=40, default=data.PERSON["first_name"])
    last_name = models.CharField("Big heading, second line", max_length=40, default=data.PERSON["last_name"])
    role = models.CharField("Current job title", max_length=120, default=data.PERSON["role"])
    org = models.CharField("Current organisation", max_length=120, default=data.PERSON["org"])
    intro = models.TextField(
        "Introduction under the name", max_length=400, default=data.SITE_TEXT["intro"],
        help_text="Put a star on each side of a phrase to highlight it, like *the software industry*.",
    )
    email = models.EmailField("Email address", default=data.PERSON["email"],
                              help_text="Visitors' email apps open addressed to this.")
    linkedin = models.URLField("LinkedIn address", default=data.PERSON["linkedin"])
    first_year = models.PositiveIntegerField(
        "Year of first job", default=data.FIRST_YEAR,
        help_text="Used for the 'years' number. It counts up on its own every year.",
    )

    photo_large = models.BinaryField(null=True, blank=True, editable=False)
    photo_small = models.BinaryField(null=True, blank=True, editable=False)
    photo_updated = models.DateTimeField(null=True, blank=True, editable=False)
    photo_alt = models.CharField("Photo description", max_length=200, default=data.PERSON["photo_alt"],
                                 help_text="Read aloud for people who cannot see the photo.")

    career_heading = models.CharField("Career section heading", max_length=120, default=data.SITE_TEXT["career_heading"])
    profile_heading = models.CharField("Skills section heading", max_length=120, default=data.SITE_TEXT["profile_heading"])
    achievements_heading = models.CharField("Achievements section heading", max_length=120, default=data.SITE_TEXT["achievements_heading"],
                                            help_text="The Achievements section only appears once you add one.")
    contact_heading = models.CharField("Contact heading", max_length=60, default=data.SITE_TEXT["contact_heading"])
    contact_lead = models.CharField("Line under the contact heading", max_length=200, default=data.SITE_TEXT["contact_lead"])

    years_label = models.CharField("Number 1 label", max_length=40, default=data.SITE_TEXT["years_label"])
    industries_label = models.CharField("Number 2 label", max_length=40, default=data.SITE_TEXT["industries_label"])
    organisations_label = models.CharField("Number 3 label", max_length=40, default=data.SITE_TEXT["organisations_label"])
    roles_label = models.CharField("Number 4 label", max_length=40, default=data.SITE_TEXT["roles_label"])

    meta_description = models.CharField(
        "Search engine description", max_length=300, default=data.SITE_TEXT["meta_description"],
        help_text="Shown under the link in Google and in link previews.",
    )
    builder_credit = models.CharField(
        "Footer credit", max_length=120, blank=True, default=data.BUILDER_CREDIT or "",
        help_text="Leave empty to hide it.",
    )

    class Meta:
        verbose_name = "Profile and headings"
        verbose_name_plural = "Profile and headings"

    def __str__(self):
        return self.name


class Era(Ordered):
    name = models.CharField("Chapter name", max_length=60, help_text="For example: Software, Retail, Education.")
    years = models.CharField("Years", max_length=40, help_text="For example: 2014 – 2016.")
    gloss = models.CharField("One-line summary", max_length=160, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "Career chapter"
        verbose_name_plural = "Career chapters"

    def __str__(self):
        return f"{self.name} ({self.years})"


class Position(Ordered):
    era = models.ForeignKey(Era, on_delete=models.CASCADE, related_name="positions", verbose_name="Career chapter")
    organisation = models.CharField(max_length=120)
    dates = models.CharField("Dates", max_length=60, help_text="Free text, for example: Nov 2018 – Apr 2025.")
    current = models.BooleanField("Current role", default=False, help_text="Adds a gold 'Current role' tag.")

    class Meta(Ordered.Meta):
        ordering = ["era__order", "order", "id"]
        verbose_name = "Work experience"
        verbose_name_plural = "Work experience"

    def __str__(self):
        return f"{self.organisation} ({self.dates})"


class Role(Ordered):
    position = models.ForeignKey(Position, on_delete=models.CASCADE, related_name="roles")
    title = models.CharField("Job title", max_length=160)
    dates = models.CharField("Dates", max_length=60, blank=True, help_text="Shown only when the organisation has more than one title.")
    points = models.TextField("Details", blank=True, help_text="One bullet point per line. Leave empty for none.")

    def bullet_list(self):
        return [line.strip() for line in self.points.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class HeroFact(Ordered):
    icon = models.CharField(max_length=20, choices=ICONS, default="briefcase")
    title = models.CharField(max_length=140)
    meta = models.CharField("Small line", max_length=80, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "Highlight under the introduction"
        verbose_name_plural = "Highlights under the introduction"

    def __str__(self):
        return self.title


class FloatCard(Ordered):
    icon = models.CharField(max_length=20, choices=ICONS, default="briefcase")
    title = models.CharField(max_length=100)
    meta = models.CharField("Small line", max_length=80, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "Floating card by the photo"
        verbose_name_plural = "Floating cards by the photo (first two are shown)"

    def __str__(self):
        return self.title


class TickerSkill(Ordered):
    name = models.CharField(max_length=80)

    class Meta(Ordered.Meta):
        verbose_name = "Scrolling skill"
        verbose_name_plural = "Scrolling skills (second moving row)"

    def __str__(self):
        return self.name


class TopSkill(Ordered):
    name = models.CharField(max_length=80)
    icon = models.CharField(max_length=20, choices=ICONS, default="compass")

    class Meta(Ordered.Meta):
        verbose_name = "Top skill"
        verbose_name_plural = "Top skills"

    def __str__(self):
        return self.name


class Education(Ordered):
    degree = models.CharField(max_length=160)
    field = models.CharField("Subject", max_length=160, blank=True)
    school = models.CharField(max_length=160)
    years = models.CharField(max_length=40, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "Education"
        verbose_name_plural = "Education"

    def __str__(self):
        return self.degree


class Certification(Ordered):
    title = models.CharField(max_length=200)

    class Meta(Ordered.Meta):
        verbose_name = "Certification"
        verbose_name_plural = "Certifications"

    def __str__(self):
        return self.title


class Achievement(Ordered):
    title = models.CharField(max_length=160)
    year = models.CharField("Year or date", max_length=40, blank=True)
    issuer = models.CharField("Awarded by", max_length=160, blank=True)
    description = models.TextField(blank=True, max_length=500)

    class Meta(Ordered.Meta):
        verbose_name = "Achievement"
        verbose_name_plural = "Achievements"

    def __str__(self):
        return self.title


class ContactTopic(Ordered):
    label = models.CharField("Button title", max_length=60)
    hint = models.CharField("Small line", max_length=100, blank=True)
    icon = models.CharField(max_length=20, choices=ICONS, default="spark")
    subject = models.CharField("Email subject", max_length=120)
    body = models.TextField("Email starting message", blank=True, help_text="This text is already typed in when the visitor's email app opens.")

    class Meta(Ordered.Meta):
        verbose_name = "Contact topic"
        verbose_name_plural = "Contact topics"

    def __str__(self):
        return self.label
