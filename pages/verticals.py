class verticals:
    def __init__(self,page):
        self.page=page
        self.Verticals = page.locator('(//a[text() = "Verticals"])[1]')

    #Trading
        self.trading=page.locator('//li[@data-id="trading"]')
        self.sst=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
        self.pt=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        self.cfd=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        self.tm=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.at=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.ct=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.wb=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        self.trading_options = [self.sst, self.pt, self.cfd, self.tm, self.at, self.ct, self.wb]

        # # 2. Retail & eCommerce
        self.retail_ecommerce = page.locator('//li[@data-id="retailEcommerce"]')
        
        self.wd=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.ad=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
    
    
        self.retail_list=[self.wd,self.ad]

    # # 3. Healthcare
        self.healthcare = page.locator('//li[@data-id="healthcare"]')
        self.dn=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.ht=page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        self.healthcare_links=[self.dn,self.ht]

    # 4. Fintech
        self.fintech = page.locator('//li[@data-id="fintech"]')
    
        self.pos=page.locator(f'(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.cm=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        self.fintech_links=[self.pos,self.cm]

    # 5. Custom App
        self.custom_app = page.locator('//li[@data-id="customApp"]')

   
        self.dd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.hd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.tv=page.locator(f'(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        self.da=page.locator(f'(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.crm=page.locator(f'(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        self.cc=page.locator(f'(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        self.erp=page.locator(f'(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.el=page.locator(f'(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        self.re=page.locator(f'(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
        self.custom_app_links=[self.dd,self.hd,self.tv,self.da,self.crm,self.cc,self.erp,self.el,self.re]


    def trading_Op_click(self):
          for i in self.trading_options:
            self.Verticals.hover()
            self.trading.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
    
    def ecom_Op_click(self):
        for i in self.retail_list:
          self.Verticals.hover()
          self.retail_ecommerce.hover()
          i.click()
          self.page.wait_for_load_state("load")
          self.page.go_back()


    def healthcare_Op_click(self):
     for i in self.healthcare_links:
        self.Verticals.hover()
        self.healthcare.hover()
        i.click()
        self.page.wait_for_load_state("load")
        self.page.go_back()

    def fintech_Op_click(self):
     for i in self.fintech_links:
        self.Verticals.hover()
        self.fintech.hover()
        i.click()
        self.page.wait_for_load_state("load")
        self.page.go_back()

    def Custom_Op_Click(self):
     for i in self.custom_app_links:
        self.Verticals.hover()
        self.custom_app.hover()
        i.click()
        self.page.wait_for_load_state("load")
        self.page.go_back()
