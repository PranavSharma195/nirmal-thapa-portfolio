import io

from django import forms
from django.db import models
from django.contrib import admin, messages
from django.utils import timezone
from django.utils.html import format_html

from .models import (Achievement, Certification, ContactTopic, Education, Era, FloatCard, HeroFact,
                     Position, Role, SiteSettings, TickerSkill, TopSkill)

admin.site.site_header = "Edit your portfolio"
admin.site.site_title = "Portfolio editor"
admin.site.index_title = "Everything on the website can be edited here. Changes appear on the live site straight away."

PHOTO_RATIO = 15 / 16  # width / height of the portrait frame on the page


def make_photo_versions(uploaded):
    """Crops the upload to the portrait frame and returns (large, small) WebP bytes."""
    from PIL import Image, ImageOps

    img = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGB")
    w, h = img.size
    if w / h > PHOTO_RATIO:                       # too wide: trim the sides equally
        new_w = round(h * PHOTO_RATIO)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:                                         # too tall: trim mostly from the bottom (keeps the face)
        new_h = round(w / PHOTO_RATIO)
        top = round((h - new_h) * 0.15)
        img = img.crop((0, top, w, top + new_h))

    out = []
    for width in (1200, 700):
        target = min(width, img.width)
        copy = img.resize((target, round(target / PHOTO_RATIO)), Image.LANCZOS)
        buf = io.BytesIO()
        copy.save(buf, "WEBP", quality=90, method=6)
        out.append(buf.getvalue())
    return out


class SiteSettingsForm(forms.ModelForm):
    new_photo = forms.ImageField(
        label="Upload a new photo", required=False,
        help_text="JPG, PNG or WebP, under 4 MB. A portrait with the face in the top half works best. It is cropped to fit the frame automatically.",
    )

    class Meta:
        model = SiteSettings
        fields = "__all__"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    form = SiteSettingsForm
    readonly_fields = ["current_photo"]
    fieldsets = [
        ("Name and job", {"fields": ["name", "first_name", "last_name", "role", "org", "intro"]}),
        ("Photo", {"fields": ["current_photo", "new_photo", "photo_alt"]}),
        ("How people reach you", {"fields": ["email", "linkedin"]}),
        ("Numbers strip", {"fields": ["first_year", "years_label", "industries_label", "organisations_label", "roles_label"]}),
        ("Section headings", {"fields": ["career_heading", "profile_heading", "achievements_heading", "contact_heading", "contact_lead"]}),
        ("Search engines and footer", {"fields": ["meta_description", "builder_credit"]}),
    ]

    def current_photo(self, obj):
        if obj and obj.photo_large:
            return format_html('<img src="/photo/small.webp?v={}" style="height:180px;border-radius:12px">', int(obj.photo_updated.timestamp()))
        return "Using the original photo that came with the site."
    current_photo.short_description = "Current photo"

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def save_model(self, request, obj, form, change):
        upload = form.cleaned_data.get("new_photo")
        if upload:
            try:
                obj.photo_large, obj.photo_small = make_photo_versions(upload)
                obj.photo_updated = timezone.now()
            except Exception:
                messages.error(request, "That photo could not be read. Try a JPG or PNG. Everything else was saved.")
        super().save_model(request, obj, form, change)


class OrderedAdmin(admin.ModelAdmin):
    list_editable = ["order"]
    save_on_top = True


class RoleInline(admin.StackedInline):
    model = Role
    extra = 1
    fields = ["title", "dates", "points", "order"]
    formfield_overrides = {models.TextField: {"widget": forms.Textarea(attrs={"rows": 4, "cols": 80})}}


@admin.register(Era)
class EraAdmin(OrderedAdmin):
    list_display = ["name", "years", "gloss", "order"]


@admin.register(Position)
class PositionAdmin(OrderedAdmin):
    list_display = ["organisation", "dates", "era", "current", "order"]
    list_filter = ["era"]
    search_fields = ["organisation", "roles__title"]
    inlines = [RoleInline]


@admin.register(HeroFact)
class HeroFactAdmin(OrderedAdmin):
    list_display = ["title", "meta", "icon", "order"]


@admin.register(FloatCard)
class FloatCardAdmin(OrderedAdmin):
    list_display = ["title", "meta", "icon", "order"]


@admin.register(TickerSkill)
class TickerSkillAdmin(OrderedAdmin):
    list_display = ["name", "order"]


@admin.register(TopSkill)
class TopSkillAdmin(OrderedAdmin):
    list_display = ["name", "icon", "order"]


@admin.register(Education)
class EducationAdmin(OrderedAdmin):
    list_display = ["degree", "school", "years", "order"]


@admin.register(Certification)
class CertificationAdmin(OrderedAdmin):
    list_display = ["title", "order"]


@admin.register(Achievement)
class AchievementAdmin(OrderedAdmin):
    list_display = ["title", "year", "issuer", "order"]


@admin.register(ContactTopic)
class ContactTopicAdmin(OrderedAdmin):
    list_display = ["label", "subject", "icon", "order"]
