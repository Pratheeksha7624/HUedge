from Pages.Login_page import Login_Page
from config import Username, Password
from Pages.Demand_page import Demand_Page
from Pages.Creat_page import Create_Page

def test_Create(page):
    login=Login_Page(page)
    login.login(Username, Password)
    login.close_popup_if_present()
    login.verify_dashboard()
    login.verify_header()
    login.verify_profile()
    create_pursuit=Create_Page(page)
    create_pursuit.Creat_form()
    create_pursuit.validate_mandatoryfields()
    client_name = create_pursuit.Client_create()
    print(f"Client used in test: {client_name}", flush=True)
    create_pursuit.creatpursuit()
    demand=Demand_Page(page)
    demand.Demand_Pursuit(client_name)
