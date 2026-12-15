
import pytest
from pages.socialmedia import socialmedia


@pytest.mark.social
def test_SocialMedia(page):
    sm = socialmedia(page)
    sm.socialmediapageclick()
