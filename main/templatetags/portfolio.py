import re

from django import template
from django.utils.html import conditional_escape
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def highlight(text):
    """Turns *phrase* into a highlighted span (three colours, in turn)."""
    count = [0]

    def swap(match):
        count[0] += 1
        return f'<span class="hl hl--{(count[0] - 1) % 3 + 1}">{match.group(1)}</span>'

    safe = conditional_escape(text)
    return mark_safe(re.sub(r"\*([^*]+)\*", swap, str(safe)))
