import pytest
from pages.blog import blog

@pytest.mark.blog
def test_Blog(page):
    tr = blog(page)
    tr.Blog_Op_click()