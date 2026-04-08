from playwright.sync_api import expect

class Dashboard_Page:
    def __init__(self, page):
     self.page = page  
     self.cards=page.locator('//section[@class="sc-iGgWBk kuhZOx filter-cards-section"]//div[contains(@class, "ant-card") and contains(@class, "ant-card-body")]')
     self.list=page.locator('//h3[@class="sc-dLMFT ljnIHJ pursuit-table-title pursuit-table-title"]')
     self.menu1=page.locator('//button[@class="_menuItem_1tt27_90"]')
     self.options=page.locator('//button[@class="_menuItem_1tt27_90"]')
     self.demand=page.locator('//div[text()="Demand Pursuits"]')
     self.create=page.locator('div:has-text("Create Pursuit")')

    def dashboard(self):
     expect(self.cards.first).to_be_visible(timeout=10000)
     count = self.cards.count()
     assert count > 0, "No dashboard cards found"
     print(f"Total cards: {count}")
     for i in range(count):
       text = self.cards.nth(i).text_content()
       if text:
        print(f"Card {i + 1}: {text.strip()}")
    
     return count
    
        
    def menu(self):
        expect(self.list).to_be_visible(timeout=5000)
        expect(self.list).to_contain_text("List of all Pursuits")
        expect(self.menu1).to_be_visible(timeout=5000)
        self.menu1.click()
        expect(self.menu1).to_contain_text("Collapse", timeout=5000)
        expect(self.demand).to_be_visible(timeout=5000)
        print("Verified the menu", flush=True)

          
