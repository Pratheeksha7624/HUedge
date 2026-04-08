from playwright.sync_api import expect
class Logout_Page:
    def __init__(self, page):
        self.page = page
        self.Profile=page.locator('//div[@class="user-profile-trigger-info"]')
        self.logout=page.locator("//span[text()='Logout']")
        self.login=page.locator("//span[text()='Login using SSO']")
    


    def Logout(self):
      expect(self.Profile).to_be_visible()
      self.Profile.click()
      expect(self.logout).to_be_visible()
      self.logout.click()
      expect(self.login).to_have_text("Login using SSO")
      print("Sucessfully Logout", flush=True)
