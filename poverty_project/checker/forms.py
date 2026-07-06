"""
forms.py  –  Form validation helpers for the Add Family form.
"""
from .models import COMMUNITIES


def validate_family_form(form_data):
    """
    Validate POST data from the add_family form.
    Returns (errors: list[str], cleaned: dict).
    cleaned is only populated when errors is empty.
    """
    family_name = form_data.get("family_name", "").strip()
    members     = form_data.get("members",     "").strip()
    income      = form_data.get("income",      "").strip()
    location    = form_data.get("location",    "").strip()
    community   = form_data.get("community",   "OC").strip().upper()

    errors    = []
    income_val = None

    if not family_name:
        errors.append("Family name is required.")
    if not members.isdigit() or int(members) < 1:
        errors.append("Members must be a positive number.")
    try:
        income_val = float(income)
    except ValueError:
        errors.append("Income must be a valid number.")
    if not location:
        errors.append("Location is required.")
    if community not in COMMUNITIES:
        errors.append("Select a valid community.")

    cleaned = {}
    if not errors:
        cleaned = {
            "family_name": family_name,
            "members":     int(members),
            "income":      income_val,
            "location":    location,
            "community":   community,
        }
    return errors, cleaned
