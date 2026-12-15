import pytest
from pages.portfolio import portfolio

@pytest.mark.port
def test_Portfolio(page):
    pf = portfolio(page)
    pf.portfolio_op_click()