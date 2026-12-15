class blog:
  def __init__(self,page):
        self.page=page

        self.Blog = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')

        self.ad = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[1]')
        self.ai = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"])[1]')
        self.cm = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"])[1]')
        self.crm = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"])[1]')
        self.dm = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"])[1]')
        self.ecd = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[1]')
        self.em = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])[1]')
        self.gd = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[1]')
        self.sic = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])[1]')
        self.sd = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])[1]')
        self.ux = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[1]')
        self.wd = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[1]')

        self.blg_list = [self.ad,self.ai,self.cm,self.crm,self.dm,self.ecd,self.em,self.gd,self.sic,self.sd,self.ux,self.wd]
   
  def Blog_Op_click(self):
        self.Blog.click()
        for i in self.blg_list:
          i.click()
          self.page.wait_for_load_state("load")
          self.page.go_back(wait_until="commit")
