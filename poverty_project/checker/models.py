"""
models.py  –  Data constants and core business-logic helpers.
"""

COMMUNITIES = ["SC", "ST", "BC", "MBC", "OC"]

FOOD_SCHEMES = {
    "Amma Unavagam":     {"link": "https://www.tn.gov.in/scheme/data_view/1"},
    "Free Ration (PDS)": {"link": "https://www.tnpds.gov.in/"},
}

EMPLOYMENT_BPL = {
    "MNREGA":                        {"link": "https://nrega.nic.in/"},
    "Skill Training Program (NSDC)": {"link": "https://www.nsdcindia.org/"},
}

EMPLOYMENT_MID = {
    "Skill Development Program": {"link": "https://www.nsdcindia.org/"},
    "PMKVY":                     {"link": "https://www.pmkvyofficial.org/"},
}

SCHOLARSHIP_SCHEMES = {
    "SC": {
        "Below Poverty Line": [
            {"name": "SC/ST Pre-Matric Scholarship",         "link": "https://scholarships.gov.in/"},
            {"name": "SC/ST Post-Matric Scholarship",        "link": "https://scholarships.gov.in/"},
            {"name": "Dr. Ambedkar Post-Matric Scholarship", "link": "https://socialjustice.gov.in/"},
            {"name": "TN CM Special Scholarship for SC",     "link": "https://www.tnsche.ac.in/"},
        ],
        "Middle Class": [
            {"name": "SC/ST Post-Matric Scholarship",  "link": "https://scholarships.gov.in/"},
            {"name": "NSP Merit-cum-Means Scholarship", "link": "https://scholarships.gov.in/"},
        ],
        "Above Poverty Line": [],
    },
    "ST": {
        "Below Poverty Line": [
            {"name": "ST Pre-Matric Scholarship",       "link": "https://scholarships.gov.in/"},
            {"name": "ST Post-Matric Scholarship",      "link": "https://scholarships.gov.in/"},
            {"name": "Top Class Education Scheme (ST)", "link": "https://tribal.nic.in/"},
        ],
        "Middle Class":       [{"name": "ST Post-Matric Scholarship", "link": "https://scholarships.gov.in/"}],
        "Above Poverty Line": [],
    },
    "BC": {
        "Below Poverty Line": [
            {"name": "BC Pre-Matric Scholarship (TN)",  "link": "https://www.tnsche.ac.in/"},
            {"name": "BC Post-Matric Scholarship (TN)", "link": "https://www.tnsche.ac.in/"},
            {"name": "NSP Central Sector Scholarship",  "link": "https://scholarships.gov.in/"},
        ],
        "Middle Class": [
            {"name": "BC Post-Matric Scholarship (TN)", "link": "https://www.tnsche.ac.in/"},
            {"name": "Merit Scholarship (NSP)",          "link": "https://scholarships.gov.in/"},
        ],
        "Above Poverty Line": [{"name": "Merit Scholarship (NSP)", "link": "https://scholarships.gov.in/"}],
    },
    "MBC": {
        "Below Poverty Line": [
            {"name": "MBC Pre-Matric Scholarship (TN)",           "link": "https://www.tnsche.ac.in/"},
            {"name": "MBC Post-Matric Scholarship (TN)",          "link": "https://www.tnsche.ac.in/"},
            {"name": "Moovalur Ramamirtham Ammaiyar Scholarship", "link": "https://www.tnsche.ac.in/"},
        ],
        "Middle Class":       [{"name": "MBC Post-Matric Scholarship (TN)", "link": "https://www.tnsche.ac.in/"}],
        "Above Poverty Line": [],
    },
    "OC": {
        "Below Poverty Line": [
            {"name": "PM Scholarship Scheme",          "link": "https://scholarships.gov.in/"},
            {"name": "NSP Central Sector Scholarship", "link": "https://scholarships.gov.in/"},
        ],
        "Middle Class": [
            {"name": "NSP Central Sector Scholarship", "link": "https://scholarships.gov.in/"},
            {"name": "Merit Scholarship (NSP)",         "link": "https://scholarships.gov.in/"},
        ],
        "Above Poverty Line": [{"name": "Merit Scholarship (NSP)", "link": "https://scholarships.gov.in/"}],
    },
}


def classify_poverty(income):
    """Return poverty-status string based on monthly income."""
    income = float(income)
    if income < 10000:
        return "Below Poverty Line"
    elif income <= 30000:
        return "Middle Class"
    else:
        return "Above Poverty Line"


def recommend_schemes(poverty_status, community="OC"):
    """Return dict of Food / Education / Employment scheme lists."""
    community = (community or "OC").upper()
    if community not in COMMUNITIES:
        community = "OC"
    schemes = {"Food": [], "Education": [], "Employment": []}
    if poverty_status == "Below Poverty Line":
        schemes["Food"]       = [{"name": k, "link": v["link"]} for k, v in FOOD_SCHEMES.items()]
        schemes["Education"]  = SCHOLARSHIP_SCHEMES.get(community, {}).get("Below Poverty Line", [])
        schemes["Employment"] = [{"name": k, "link": v["link"]} for k, v in EMPLOYMENT_BPL.items()]
    elif poverty_status == "Middle Class":
        schemes["Education"]  = SCHOLARSHIP_SCHEMES.get(community, {}).get("Middle Class", [])
        schemes["Employment"] = [{"name": k, "link": v["link"]} for k, v in EMPLOYMENT_MID.items()]
    else:
        schemes["Education"]  = SCHOLARSHIP_SCHEMES.get(community, {}).get("Above Poverty Line", [])
    return schemes
