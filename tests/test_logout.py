from Pages.Login_page import Login_Page
from config import Username, Password
from Pages.Logout_page import Logout_Page
def test_Logout(page):
    login=Login_Page(page)
    login.login(Username, Password)
    login.close_popup_if_present()
    login.verify_dashboard()
    login.verify_header()
    login.verify_profile()
    logout=Logout_Page(page)
    logout.Logout()