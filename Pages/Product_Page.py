from Pages.Base_Page import BasePage
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

class Productpage(BasePage):
  
  search_xpath=(By.XPATH,"//input[@id='twotabsearchtextbox']")
  searchBtn_xpath=(By.XPATH,"//input[@id='nav-search-submit-button']")
  productDet_xpath=(By.XPATH,"//div[@class='a-section aok-relative s-image-fixed-height']//img[@alt='Sponsored Ad - Apple iPhone 16 128 GB: 5G Mobile Phone with Camera Control, A18 Chip and a Big Boost in Battery Life. Work...']")
  addcart_xpath=(By.ID,"add-to-cart-button")
  close_xpath = (By.XPATH,"//a[@aria-label='Exit this panel and return to the product page.']")
  cartitems_xpath=(By.XPATH,"//span[starts-with(@id,'nav-cart-count')]")

  buyn_xpath=(By.ID,'buy-now-button')

  imgcheck_xpath=(By.XPATH,"//img[@id='landingImage']")

  def __init__(self, driver):
    super().__init__(driver)
    self.wait=WebDriverWait(driver,10)


  def searchProduct(self,text):
    self.enter_text(self.search_xpath,text)
    self.click_btn(self.searchBtn_xpath)

  def productDetails(self):

    original_window=self.driver.current_window_handle
    
    self.find(self.productDet_xpath).click()

    self.wait.until(EC.number_of_windows_to_be(2))
    
    new_window=(set(self.driver.window_handles)-{original_window}).pop()

    self.driver.switch_to.window(new_window)

  def hoveImage(self):
    
   img=self.find(self.imgcheck_xpath)
   ActionChains(self.driver).move_to_element(img).perform()
  
  def addtocartbtn(self):
    self.click_btn(self.addcart_xpath)

  def closecart(self):
    try:
      WebDriverWait(self.driver, 5).until(
          EC.element_to_be_clickable(self.close_xpath)
      ).click()
    except TimeoutException:
      pass

  def cart(self):
    
    try:
      c=WebDriverWait(self.driver,5).until(EC.visibility_of_element_located(self.cartitems_xpath))
      return c.text
    except TimeoutException:
      pass      

  def buynowbtn(self):
    self.click_btn(self.buyn_xpath)
