"""
settings.py  –  Flask application factory and translations.
"""
import os
from flask import Flask, session

TRANSLATIONS = {
    "en": {
        "nav_home":"🏠 Home","nav_add":"➕ Add Family","nav_reports":"📋 Reports",
        "nav_schemes":"📜 Schemes","lang_switch":"தமிழில் பார்க்க",
        "home_title":"Smart Poverty & Welfare Scheme Management System",
        "home_subtitle":"Identify vulnerable families and recommend the right government welfare schemes automatically.",
        "home_badge":"🇮🇳 Government Welfare Portal",
        "btn_add":"➕ Add Family Details","btn_reports":"📋 View Reports",
        "stat_total":"Total Families Registered","stat_bpl":"Below Poverty Line",
        "quick_title":"Quick Actions","how_title":"How It Works",
        "add_title":"➕ Add Family Details",
        "add_subtitle":"Enter the family information to assess poverty status.",
        "lbl_name":"👨‍👩‍👧 Family Name","lbl_members":"👥 Number of Members",
        "lbl_location":"📍 Location / Village","lbl_income":"💰 Monthly Income (₹)",
        "lbl_community":"🏷️ Community",
        "hint_members":"Total people in the household",
        "hint_income":"Total household monthly income in Rupees",
        "hint_community":"Select the community the family belongs to",
        "btn_submit":"🔍 Assess & Save Family","btn_cancel":"← Cancel",
        "rules_title":"📌 Classification Rules",
        "rule1":"💰 Income < ₹10,000 → Below Poverty Line",
        "rule2":"💰 Income ₹10,000–₹30,000 → Middle Class",
        "rule3":"💰 Income > ₹30,000 → Above Poverty Line",
        "result_title":"Assessment Result","lbl_income_r":"Monthly Income",
        "lbl_poverty":"Poverty Status","lbl_household":"Household Size",
        "lbl_location_r":"Location","lbl_community_r":"Community","lbl_persons":"persons",
        "schemes_title":"📜 Recommended Government Schemes",
        "cat_food":"🍱 Food Schemes","cat_edu":"🎓 Education / Scholarship Schemes",
        "cat_employ":"💼 Employment Schemes",
        "btn_add_another":"➕ Add Another Family","btn_view_all":"📋 View All Reports",
        "btn_back_home":"🏠 Back to Home","no_scheme":"Not eligible",
        "rep_title":"📋 Family Reports",
        "rep_subtitle":"View and filter all registered families.",
        "filter_all":"👥 All Families","filter_poor":"📉 Below Poverty Line",
        "btn_add_family":"➕ Add Family","showing":"Showing","records":"record(s)",
        "th_no":"#","th_name":"Family Name","th_members":"Members",
        "th_income":"Income (₹)","th_location":"Location","th_community":"Community",
        "th_poverty":"Poverty Status","th_action":"Action","btn_delete":"🗑 Delete",
        "empty_title":"No records found","empty_msg":"No families have been added yet.",
        "sch_title":"📜 Government Welfare Schemes",
        "sch_subtitle":"All available schemes by eligibility. Scholarships vary by community — use the filter below.",
        "sch_filter_label":"Filter by Community:",
        "sch_bpl_title":"Maximum Benefits","sch_bpl_desc":"Income below ₹10,000 · All scheme categories unlocked",
        "sch_mid_title":"Partial Benefits","sch_mid_desc":"Income ₹10,000–₹30,000 · Education & Employment only",
        "sch_apl_title":"Limited Eligibility","sch_apl_desc":"Income above ₹30,000 · Most schemes not applicable",
        "sch_cta":"➕ Register a Family to Get Recommendations",
        "not_eligible":"Not eligible for this category",
        "visit_scheme":"Visit Scheme →",
    },
    "ta": {
        "nav_home":"🏠 முகப்பு","nav_add":"➕ குடும்பம் சேர்","nav_reports":"📋 அறிக்கைகள்",
        "nav_schemes":"📜 திட்டங்கள்","lang_switch":"View in English",
        "home_title":"நலத்திட்ட மேலாண்மை அமைப்பு",
        "home_subtitle":"பாதிக்கப்பட்ட குடும்பங்களை அடையாளம் காண்டும் சரியான அரசு திட்டங்களை பரிந்துரைக்கும்.",
        "home_badge":"🇮🇳 அரசு நலத்திட்ட இணையதளம்",
        "btn_add":"➕ குடும்ப விவரம் சேர்","btn_reports":"📋 அறிக்கை காண்க",
        "stat_total":"பதிவு செய்த குடும்பங்கள்","stat_bpl":"வறுமைக் கோட்டிற்கு கீழே",
        "quick_title":"விரைவு செயல்கள்","how_title":"எப்படி செயல்படுகிறது",
        "add_title":"➕ குடும்ப விவரங்களை சேர்க்கவும்",
        "add_subtitle":"குடும்பத்தின் தகவல்களை உள்ளிட்டு நிலையை மதிப்பீடு செய்யுங்கள்.",
        "lbl_name":"👨‍👩‍👧 குடும்பப் பெயர்","lbl_members":"👥 உறுப்பினர்கள் எண்ணிக்கை",
        "lbl_location":"📍 இடம் / கிராமம்","lbl_income":"💰 மாத வருமானம் (₹)",
        "lbl_community":"🏷️ சமூகம்",
        "hint_members":"குடும்பத்தில் மொத்த நபர்கள்",
        "hint_income":"மொத்த மாத வருமானம் ரூபாயில்",
        "hint_community":"குடும்பம் சேர்ந்த சமூகத்தை தேர்ந்தெடுக்கவும்",
        "btn_submit":"🔍 மதிப்பீடு செய்து சேமி","btn_cancel":"← ரத்து செய்",
        "rules_title":"📌 வகைப்படுத்தல் விதிகள்",
        "rule1":"💰 வருமானம் < ₹10,000 → வறுமைக் கோட்டிற்கு கீழே",
        "rule2":"💰 வருமானம் ₹10,000–₹30,000 → நடுத்தர வர்க்கம்",
        "rule3":"💰 வருமானம் > ₹30,000 → வறுமைக் கோட்டிற்கு மேலே",
        "result_title":"மதிப்பீட்டு முடிவு","lbl_income_r":"மாத வருமானம்",
        "lbl_poverty":"வறுமை நிலை","lbl_household":"குடும்ப அளவு",
        "lbl_location_r":"இடம்","lbl_community_r":"சமூகம்","lbl_persons":"நபர்கள்",
        "schemes_title":"📜 பரிந்துரைக்கப்பட்ட அரசு திட்டங்கள்",
        "cat_food":"🍱 உணவு திட்டங்கள்","cat_edu":"🎓 கல்வி / உதவித்தொகை திட்டங்கள்",
        "cat_employ":"💼 வேலைவாய்ப்பு திட்டங்கள்",
        "btn_add_another":"➕ மேலும் ஒரு குடும்பம் சேர்","btn_view_all":"📋 அனைத்தும் காண்க",
        "btn_back_home":"🏠 முகப்பிற்கு திரும்பு","no_scheme":"தகுதியற்றது",
        "rep_title":"📋 குடும்ப அறிக்கைகள்",
        "rep_subtitle":"பதிவு செய்த அனைத்து குடும்பங்களையும் வடிகட்டி பாருங்கள்.",
        "filter_all":"👥 அனைத்து குடும்பங்கள்","filter_poor":"📉 வறுமைக் கோட்டிற்கு கீழே",
        "btn_add_family":"➕ குடும்பம் சேர்","showing":"காட்டுகிறது","records":"பதிவு(கள்)",
        "th_no":"#","th_name":"குடும்பப் பெயர்","th_members":"உறுப்பினர்கள்",
        "th_income":"வருமானம் (₹)","th_location":"இடம்","th_community":"சமூகம்",
        "th_poverty":"வறுமை நிலை","th_action":"செயல்","btn_delete":"🗑 நீக்கு",
        "empty_title":"பதிவுகள் இல்லை","empty_msg":"இன்னும் எந்த குடும்பமும் சேர்க்கப்படவில்லை.",
        "sch_title":"📜 அரசு நலத்திட்டங்கள்",
        "sch_subtitle":"தகுதியின் படி அனைத்து திட்டங்களும். உதவித்தொகை சமூகத்தின் படி மாறும் — கீழே வடிகட்டவும்.",
        "sch_filter_label":"சமூகம் தேர்ந்தெடு:",
        "sch_bpl_title":"அதிகபட்ச சலுகைகள்","sch_bpl_desc":"வருமானம் ₹10,000 க்கும் குறைவாக · அனைத்து வகை திட்டங்களும்",
        "sch_mid_title":"பகுதி சலுகைகள்","sch_mid_desc":"வருமானம் ₹10,000–₹30,000 · கல்வி & வேலை திட்டங்கள் மட்டும்",
        "sch_apl_title":"குறைந்த தகுதி","sch_apl_desc":"வருமானம் ₹30,000 க்கும் மேல் · பெரும்பாலான திட்டங்கள் பொருந்தாது",
        "sch_cta":"➕ பரிந்துரை பெற குடும்பத்தை பதிவு செய்யுங்கள்",
        "not_eligible":"தகுதி இல்லை",
        "visit_scheme":"திட்டத்தை பார் →",
    },
}


def create_app():
    """Flask application factory."""
    app = Flask(
        __name__,
        template_folder="../checker/templates",
        static_folder="../static",
    )
    app.secret_key = os.environ.get("SECRET_KEY", "welfare_secret_key_2024")
    app.jinja_env.globals.update(enumerate=enumerate)

    def t(key):
        lang = session.get("lang", "en")
        return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)

    @app.context_processor
    def inject_globals():
        return dict(t=t, current_lang=session.get("lang", "en"))

    from .urls import register_routes
    register_routes(app)

    return app
