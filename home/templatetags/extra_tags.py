from django import template
from datetime import datetime, timezone



register = template.Library()

@register.filter
def divide_thousand(value):
    return int(value/1000)



@register.filter
def timesince_fa(dt, default="همین الآن"):
    now = datetime.now(timezone.utc)
    diff = now - dt
    periods = (
        (diff.days / 365, "سال"),
        (diff.days / 30, "ماه"),
        (diff.days / 7, "هفته"),
        (diff.days, "روز"),
        (diff.seconds / 3600, "ساعت"),
        (diff.seconds / 60, "دقیقه"),
        (diff.seconds, "ثانیه"),
    )
    for period, unit in periods:
        if period >= 1:
            return f"{period:.0f} {unit} قبل "
    return default