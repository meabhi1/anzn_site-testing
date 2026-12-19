import os
from Logs.customeLogger import LogGen
from Pages.Login_Page import Loginpage


class TestLogin:
    base_Url="https://www.amazon.in/"
    username = "jha909abhijeet@gmail.com"
    password = "Sachin@24"

    def test_login(self, setup):
        logger = LogGen.Logger()
        logger.info("********** Starting TestLogin: test_login **********")

        lo = Loginpage(setup)

        lo.open(self.base_Url)

        lo.signIn()

        try:
            logger.info(f"Attempting to log in with user: {self.username}")
            lo.login(self.username, self.password)
            
            #current_url = setup.current_url
            #page_title = setup.title
            #logger.info(f"Landed on URL: {current_url}")
            #logger.info(f"Landed on Title: {page_title}")

            assert "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More" in setup.title , "Not on {setup.title}"


            logger.info("********** Login Test Passed Successfully **********")

        except AssertionError as e:
            
            logger.error(f"Login Test Failed: {e}")

            folder = os.path.join("Screenshots", "Login")
            os.makedirs(folder, exist_ok=True)
            

            setup.save_screenshot(f"{folder}//loginfailed.png")
            logger.info(f"Failure screenshot saved at: {folder}")

            raise
