from config import BASE_URL

class portfolio:
    def __init__(self, page):
        self.page = page

        # Portfolio
        self.portfolio = page.locator('(//a[@href="https://www.tranktechnologies.com/portfolio"])[1]')
        self.icshm = page.locator('(//a[@href="https://www.icshomework.in/"])[1]')
        self.wiph = page.locator('(//a[@href="https://www.wingspharma.com/"])[1]')
        self.aran = page.locator('(//a[@href="https://arenasonipat.com/"])[1]')
        self.ho360 = page.locator('(//a[@href="https://home360stores.com/"])[1]')
        self.coca = page.locator('(//a[@href="https://cordscable.tranktechnologies.com/"])[1]')

    def portfolio_op_click(self):
        self.page.goto(BASE_URL)

        self.portfolio.click()
        self.page.wait_for_load_state('load')
        self.portfolio_list = [self.wiph, self.aran, self.ho360, self.coca]

        for link in self.portfolio_list:
          with self.page.context.expect_page() as new_page_info:
            link.click()

          new_page = new_page_info.value
          new_page.wait_for_load_state('load')
          new_page.close()
    