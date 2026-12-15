
import pytest
from config import BASE_URL
from pages.verticals import verticals


@pytest.mark.trading
def test_Trading(page):
    page.goto(BASE_URL)
    tr = verticals(page)
    tr.trading_Op_click()


@pytest.mark.retail
def test_Retail(page):
    page.goto(BASE_URL)
    tr = verticals(page)
    tr.ecom_Op_click()


@pytest.mark.healthcare
def test_Healthcare(page):
    page.goto(BASE_URL)
    tr = verticals(page)
    tr.healthcare_Op_click()


@pytest.mark.fintech
def test_Fintech(page):
    page.goto(BASE_URL)
    tr = verticals(page)
    tr.fintech_Op_click()


@pytest.mark.customApp
def test_Custom_App(page):
    page.goto(BASE_URL)
    tr = verticals(page)
    tr.Custom_Op_Click()
