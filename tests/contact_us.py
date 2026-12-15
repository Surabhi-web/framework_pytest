
import pytest
from pages.contactus import contact

@pytest.mark.contact
def test_Contact(page):
    tr = contact(page)
    tr.Contact_Form_Fill()
