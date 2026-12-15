from conftest import page


class verticals:
    def __init__(self,page):
        self.page=page
        self.Verticals=page.locator('(//a[text() = "Technologies"])[1]')
        self.ecomm=page.locator('//li[@data-id="ecomm"]')
        self.md=page.locator(f'(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        self.cd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        self.bc=page.locator(f'(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.cs=page.locator(f'(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        self.nop=page.locator(f'(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.ld=page.locator(f'(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        self.dd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        self.jd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        self.ed=page.locator(f'(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
        self.od=page.locator(f'(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        self.wp=page.locator(f'(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        self.sd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        self.node=page.locator(f'(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        self.wd=page.locator(f'(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        self.pd = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        self.wx=page.locator(f'(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        self.rj=page.locator(f'(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.ecomm_links=[self.md,self.cd,self.bc,self.cs,self.nop,self.ld,self.dd,self.jd,self.ed,self.od,self.wp,self.sd,self.node,self.wd,self.pd,self.wx,self.rj]

        self.mobile_app = page.locator('//li[@data-id="mobileApp"]')
    
        self.rn=page.locator(f'(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.xm=page.locator(f'(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.fm=page.locator(f'(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.sm=page.locator(f'(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.em=page.locator(f'(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.km=page.locator(f'(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.im=page.locator(f'(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.ab=page.locator(f'(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        self.mobile_links=[self.rn,self.xm,self.fm,self.sm,self.em,self.km,self.im,self.ab]


    def ecomm_Op_click(self):
          for i in self.ecomm_links:
            self.Verticals.hover()
            self.ecomm.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def mobile_Op_click(self):
       for i in self.mobile_links:
         self.Verticals.hover()
         self.mobile_app.hover()
         i.click()
         self.page.wait_for_load_state("load")
         self.page.go_back()