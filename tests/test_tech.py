import pytest

from pages.technologies import verticals


@pytest.mark.ecomm
def test_Ecomm(page):
    tr = verticals(page)
    tr.ecomm_Op_click()

@pytest.mark.mobile
def test_Mobile_App(page):
    tr = verticals(page)
    tr.mobile_Op_click()