from playwright.sync_api import expect

class Demand_Page:
    def __init__(self, page):
     self.page = page 
     self.search=page.get_by_role("button", name="search")
     self.src_client=page.get_by_role("textbox", name="Search Client, Pursuit,")
     #self.Client_Name=page.locator("//div[text()='Test_Use11']")
     self.Jupiter=page.locator("//div[text()='12tg67768']")
     #self.name=page.get_by_text("Test_Use11", exact=True)
     #self.pursuitname=page.locator("//h1[text()='Test_Use11']")
     self.ID=page.locator("//span[text()='Pursuit ID']")
     self.strtdate=page.locator("//span[text()='Start Date']")
     self.enddate=page.locator("//span[text()='End Date']")

    def Demand_Pursuit(self, client_name):
       Client_Name = self.page.locator(f"//div[text()='{client_name}']")
       name = self.page.get_by_text(client_name, exact=True)
       pursuitname = self.page.locator(f"//h1[text()='{client_name}']")
       expect(self.search).to_be_visible()
       self.search.click()
       expect(self.src_client).to_be_visible()
       self.src_client.click()
       self.src_client.fill(client_name)
       expect(Client_Name).to_be_visible()
       expect(Client_Name).to_have_text(client_name)
       expect(self.Jupiter).to_be_visible()
       expect(self.Jupiter).to_have_text("12tg67768")
       expect(name).to_be_visible()
       name.click()
       expect(pursuitname).to_contain_text(client_name)
       expect(self.ID).to_have_text("Pursuit ID")
       expect(self.strtdate).to_have_text("Start Date")
       expect(self.enddate).to_have_text("End Date")
       print("Verified Demand Pursuit", flush=True)


