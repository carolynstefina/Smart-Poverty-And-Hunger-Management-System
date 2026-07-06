"""
views.py  –  All Flask route/view functions for the checker app.
"""
from flask import render_template, request, redirect, url_for, flash, session

from .models import COMMUNITIES, classify_poverty, recommend_schemes
from .forms  import validate_family_form
from .admin  import insert_family, get_all_families, delete_family, count_families


def home():
    stats = {
        "total": count_families(),
        "bpl":   count_families({"poverty_status": "Below Poverty Line"}),
    }
    return render_template("home.html", stats=stats)


def add_family():
    if request.method == "POST":
        errors, cleaned = validate_family_form(request.form)
        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("add_family.html", communities=COMMUNITIES)

        poverty_status   = classify_poverty(cleaned["income"])
        scheme_dict      = recommend_schemes(poverty_status, cleaned["community"])
        eligible_schemes = [
            f"{cat}: {item['name']}"
            for cat, items in scheme_dict.items()
            for item in items
        ]
        record = {
            "family_name":      cleaned["family_name"],
            "members":          cleaned["members"],
            "income":           cleaned["income"],
            "location":         cleaned["location"],
            "community":        cleaned["community"],
            "poverty_status":   poverty_status,
            "eligible_schemes": eligible_schemes,
        }
        inserted_id = insert_family(record) or "demo"
        return redirect(url_for(
            "result",
            family_name    = cleaned["family_name"],
            members        = cleaned["members"],
            income         = cleaned["income"],
            location       = cleaned["location"],
            community      = cleaned["community"],
            poverty_status = poverty_status,
            record_id      = inserted_id,
        ))
    return render_template("add_family.html", communities=COMMUNITIES)


def result():
    community      = request.args.get("community", "OC")
    poverty_status = request.args.get("poverty_status", "Above Poverty Line")
    data = {
        "family_name":    request.args.get("family_name"),
        "members":        request.args.get("members"),
        "income":         request.args.get("income"),
        "location":       request.args.get("location"),
        "community":      community,
        "poverty_status": poverty_status,
    }
    scheme_dict = recommend_schemes(poverty_status, community)
    return render_template("result.html", data=data, scheme_dict=scheme_dict)


def reports():
    filter_type = request.args.get("filter", "all")
    query = {"poverty_status": "Below Poverty Line"} if filter_type == "poor" else {}
    all_records = get_all_families(query)
    return render_template("reports.html", records=all_records, filter_type=filter_type)


def schemes():
    community = request.args.get("community", "SC").upper()
    if community not in COMMUNITIES:
        community = "SC"
    all_schemes = {
        "Below Poverty Line": recommend_schemes("Below Poverty Line", community),
        "Middle Class":       recommend_schemes("Middle Class",        community),
        "Above Poverty Line": recommend_schemes("Above Poverty Line",  community),
    }
    return render_template(
        "schemes.html",
        all_schemes=all_schemes,
        communities=COMMUNITIES,
        selected_community=community,
    )


def delete_record(record_id):
    try:
        delete_family(record_id)
        flash("Record deleted successfully.", "success")
    except Exception:
        flash("Could not delete record.", "error")
    return redirect(url_for("reports"))


def set_lang(lang):
    if lang in ("en", "ta"):
        session["lang"] = lang
    return redirect(request.referrer or url_for("home"))
