import random
import string

from playwright.sync_api import expect

class Create_Page:
    def __init__(self, page):
     self.page = page  
     self.creat_page=page.locator('//button[@class="_menuItem_1tt27_90 "]')
     self.create_btn=page.locator("//span[text()='Create']")
     self.Client=page.locator("//div[text()='Client name is required']");
     self.Pursuit=page.locator("//span[text()='Pursuit name is required']")
     self.Proposal=page.locator("//div[text()='Proposal type is required']")
     self.Poject=page.locator("//div[text()='Project type is required']")
     self.Country=page.locator("//div[text()='Country is required']")
     self.Industry1=page.locator("//div[text()='Industry is required']")
     self.Sector=page.locator("//div[text()='Sector is required']")
     self.Billing=page.locator("//div[text()='Billing arrangement is required']")
     self.Date=page.locator("//div[text()='Date range is required']")
     self.Cancel_Button=page.locator("//span[text()='Cancel']")
     self.Create_Button=page.locator("//span[text()='Create']")
     self.Add_client=page.locator("//span[text()='Add New Client']")
     self.enter_client=page.locator('//input[@placeholder="Add New Client"]')
     self.role=page.locator('//input[@role="combobox"]').nth(7)

     self.industry=page.locator("#rc_select_14")
     self.industryopt=page.get_by_text("Consumer").nth(1)
     self.sector=page.locator("#rc_select_15")
     self.sectoropt=page.get_by_text("Automotive, Transportation").nth(1)
     self.save=page.get_by_role("button", name="Save")
     self.Pursuit_name=page.get_by_role("textbox", name="Enter pursuit name")
     self.propsal=page.locator("#rc_select_8")
     self.propsaldrp=page.get_by_text("RFP").nth(1)
     self.project=page.locator("#rc_select_9")
     self.projopt=page.get_by_text("Cloud Re-engg | Migration").nth(1)
     self.country=page.locator("#rc_select_10")
     self.countryopt=page.get_by_text("Albania").nth(1)
     self.Industry=page.locator("#rc_select_13")
     self.Industryopt=page.get_by_text("T&M").nth(1)
     self.startdate=page.get_by_role("textbox", name="Start date")
     self.strtfrom=page.locator("//div[text()='10']").nth(0)
     self.strtto=page.locator("//div[text()='16']").nth(0)
     self.done=page.get_by_role("button", name="Done")
     self.jupiter=page.get_by_placeholder("Enter jupiter ID")
     self.scroll=page.locator("//span[text()='Create']")
     self.creatbtn=page.locator("//span[text()='Create']")


    def Creat_form(self):
       expect(self.creat_page).to_be_visible(timeout=5000)
       self.creat_page.click()
       expect(self.create_btn).to_be_visible(timeout=5000)
       self.create_btn.click()
    def validate_mandatoryfields(self):
       expect(self.Client).to_have_text("Client name is required")
       expect(self.Pursuit).to_have_text("Pursuit name is required")
       expect(self.Proposal).to_have_text("Proposal type is required")
       expect(self.Poject).to_have_text("Project type is required")
       expect(self.Country).to_have_text("Country is required")
       expect(self.Industry1).to_have_text("Industry is required")
       expect(self.Sector).to_have_text("Sector is required")
       expect(self.Billing).to_have_text("Billing arrangement is required")
       expect(self.Date).to_have_text("Date range is required")
       expect(self.Cancel_Button).to_have_text("Cancel")
       expect(self.Create_Button).to_have_text("Create")
       print("Validated Mandatory fields", flush=True)
    
    def generate_client_name(self):
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        return f"Tt_{suffix}"

    def Client_create(self):
       client_name = self.generate_client_name()
       #expect(self.Add_client).to_be_visible()
       self.Add_client.click()
       self.enter_client.fill(client_name)
       expect(self.role).to_be_visible()
       self.role.click()
       expect(self.industry).to_be_visible()
       self.industry.click()
       expect(self.industryopt).to_be_visible()
       self.industryopt.click()
       expect(self.sector).to_be_visible()
       self.sector.click()
       expect(self.sectoropt).to_be_visible()
       self.sectoropt.click()
       expect(self.save).to_be_visible()
       self.save.click()
       print("Created new Client", flush=True)
       print(f"Created new Client: {client_name}", flush=True)
       return client_name


    def creatpursuit(self):
       expect(self.Pursuit_name).to_be_visible(timeout=5000)
       self.Pursuit_name.click()
       self.Pursuit_name.fill("prajna")
       expect(self.propsal).to_be_visible()
       self.propsal.click()
       expect(self.propsaldrp).to_be_visible()
       self.propsaldrp.click()
       expect(self.project).to_be_visible()
       self.project.click()
       expect(self.projopt).to_be_visible()
       self.projopt.click()
       expect(self.country).to_be_visible()
       self.country.click()
       expect(self.countryopt).to_be_visible()
       self.countryopt.click()
       expect(self.Industry).to_be_visible()
       self.Industry.click()
       expect(self.Industryopt).to_be_visible()
       self.Industryopt.click()
       expect(self.startdate).to_be_visible()
       self.startdate.click()
       expect(self.strtfrom).to_be_visible()
       self.strtfrom.click()
       expect(self.strtto).to_be_visible()
       self.strtto.click()
       expect(self.done).to_be_visible()
       self.done.click()
       expect(self.jupiter).to_be_visible()
       self.jupiter.fill("12tg67768")
       self.scroll.scroll_into_view_if_needed()
       expect(self.creatbtn).to_be_visible()
       self.creatbtn.click()
       self.page.reload()
       self.page.wait_for_load_state("networkidle")
       print("Created new Pursuit", flush=True)

       




       


       










