class aboutus:
    def __init__(self, page):
        self.page = page
        self.about = page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')

    def about_op_click(self):
        self.about.click()
        self.page.wait_for_load_state("load")
        self.page.wait_for_timeout(2000)
