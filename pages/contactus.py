
class contact:
    def __init__(self, page):
        self.page = page

        self.Contact = page.locator('(//a[text()="Contact us"])[1]')
        self.Name = page.locator('(//input[@placeholder="Your Name"])[2]')
        self.Mail = page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.Company = page.locator('(//input[@placeholder="Your Company"])[2]')
        self.Service = page.locator('(//select[@name="service"])[2]')
        self.Phone = page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.Message = page.locator('(//textarea[@placeholder="Message"])[2]')

    def Contact_Form_Fill(self):
        self.Contact.click()
        self.page.wait_for_timeout(2000)
        self.Name.fill("Surabhi")
        self.page.wait_for_timeout(2000)
        self.Mail.fill("surabhi@example.com")
        self.page.wait_for_timeout(2000)
        self.Company.fill("xyz")
        self.page.wait_for_timeout(2000)
        self.Service.select_option("Others")
        self.Phone.fill("7972680346")
        self.page.wait_for_timeout(2000)
        self.Message.type("Hello.")
