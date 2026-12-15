
import pytest
from pages.aboutus import aboutus

@pytest.mark.aboutUs
def test_AboutUs(page):
    tr = aboutus(page)
    tr.about_op_click()
