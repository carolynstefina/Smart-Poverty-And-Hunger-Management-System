"""
urls.py  –  URL-to-view mapping. Single place to wire routes.
"""
from checker import views

def register_routes(app):
    app.add_url_rule("/",                   "home",          views.home)
    app.add_url_rule("/add",                "add_family",    views.add_family,    methods=["GET","POST"])
    app.add_url_rule("/result",             "result",        views.result)
    app.add_url_rule("/reports",            "reports",       views.reports)
    app.add_url_rule("/schemes",            "schemes",       views.schemes)
    app.add_url_rule("/delete/<record_id>", "delete_record", views.delete_record)
    app.add_url_rule("/set_lang/<lang>",    "set_lang",      views.set_lang)
