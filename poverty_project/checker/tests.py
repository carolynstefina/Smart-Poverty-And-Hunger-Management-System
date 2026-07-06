"""
tests.py  –  Unit tests for the checker app.
Run with:  python -m pytest checker/tests.py -v
"""
import pytest
from .models import classify_poverty, recommend_schemes, COMMUNITIES
from .forms  import validate_family_form


class TestClassifyPoverty:
    def test_bpl(self):
        assert classify_poverty(5000)  == "Below Poverty Line"
        assert classify_poverty(9999)  == "Below Poverty Line"

    def test_middle(self):
        assert classify_poverty(10000) == "Middle Class"
        assert classify_poverty(30000) == "Middle Class"

    def test_apl(self):
        assert classify_poverty(30001) == "Above Poverty Line"

    def test_string_income(self):
        assert classify_poverty("8000") == "Below Poverty Line"


class TestRecommendSchemes:
    def test_bpl_has_food(self):
        assert len(recommend_schemes("Below Poverty Line", "SC")["Food"]) > 0

    def test_middle_no_food(self):
        assert recommend_schemes("Middle Class", "BC")["Food"] == []

    def test_apl_no_food_or_employment(self):
        s = recommend_schemes("Above Poverty Line", "OC")
        assert s["Food"] == [] and s["Employment"] == []

    def test_unknown_community_defaults_to_oc(self):
        assert (recommend_schemes("Below Poverty Line", "OC")["Education"] ==
                recommend_schemes("Below Poverty Line", "XYZ")["Education"])

    def test_all_communities(self):
        for c in COMMUNITIES:
            s = recommend_schemes("Below Poverty Line", c)
            assert "Food" in s and "Education" in s and "Employment" in s


class TestValidateFamilyForm:
    _valid = {"family_name": "Kumar Family", "members": "4",
              "income": "8000", "location": "Chennai", "community": "BC"}

    def test_valid(self):
        errors, cleaned = validate_family_form(self._valid)
        assert errors == []
        assert cleaned["members"] == 4 and cleaned["income"] == 8000.0

    def test_missing_name(self):
        errors, _ = validate_family_form({**self._valid, "family_name": ""})
        assert any("Family name" in e for e in errors)

    def test_invalid_members(self):
        errors, _ = validate_family_form({**self._valid, "members": "0"})
        assert any("Members" in e for e in errors)

    def test_bad_income(self):
        errors, _ = validate_family_form({**self._valid, "income": "abc"})
        assert any("Income" in e for e in errors)

    def test_bad_community(self):
        errors, _ = validate_family_form({**self._valid, "community": "ZZ"})
        assert any("community" in e.lower() for e in errors)
