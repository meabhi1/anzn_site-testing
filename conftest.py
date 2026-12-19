import pytest
from selenium import webdriver
from Pages.Login_Page import Loginpage

@pytest.fixture()
def setup(browser):
    if browser == "chrome":
        driver=webdriver.Chrome()
    elif browser=="firefox":
        driver=webdriver.Firefox()
    elif browser=="edge":
        driver=webdriver.Edge()
    else:
        driver=webdriver.Firefox()

    driver.maximize_window()
        
    yield driver
    driver.quit()


def pytest_addoption(parser):
    parser.addoption("--browse")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browse")


@pytest.fixture()

def logged_In(setup):
    
    log=Loginpage(setup)
    
    log.open("https://www.amazon.in/")
    
    log.signIn()

    log.login("jha909abhijeet@gmail.com","Sachin@24") 
    assert "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More" in setup.title , "Not on {setup.title}"
    return setup