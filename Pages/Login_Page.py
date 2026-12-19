from Pages.Base_Page import BasePage
from selenium.webdriver.common.by import By

class Loginpage(BasePage):
    
    HelloSign_xpath=(By.XPATH,"//div[@id='nav-link-accountList']")
    username_xpath=(By.XPATH,"//input[@id='ap_email_login']")
    continue_Btn_xpath=(By.XPATH,"//input[@type='submit']")
    password_xpath=(By.XPATH,"//input[@id='ap_password']")
    signIn_xpath=(By.XPATH,"//input[@id='signInSubmit']")

    def __init__(self, driver):
        super().__init__(driver)

    def signIn(self):
        self.click_btn(self.HelloSign_xpath)

    def login(self,username,password):
        self.enter_text(self.username_xpath,username)
        self.click_btn(self.continue_Btn_xpath)
        self.enter_text(self.password_xpath,password)
        self.click_btn(self.signIn_xpath)

    