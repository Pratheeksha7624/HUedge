from Pages.Login_page import Login_Page
from config import Username, Password
from Pages.Dasboard_page import Dashboard_Page

def test_Dashboard(page):
    login=Login_Page(page)
    login.login(Username, Password)
    login.close_popup_if_present()
    login.verify_dashboard()
    login.verify_header()
    login.verify_profile()
    dashboard=Dashboard_Page(page)
    dashboard.dashboard()
    dashboard.menu()
