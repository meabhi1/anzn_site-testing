from Pages.Product_Page import Productpage
import os
from Logs.customeLogger import LogGen
class TestProduct:

    searchtext="iphone"

    def test_Product(self,logged_In):

        logger=LogGen.Logger()
        
        producttest=Productpage(logged_In)

        producttest.searchProduct(self.searchtext)

        producttest.productDetails()
        #producttest.hoveImage()
        
        producttest.addtocartbtn()
        producttest.closecart()

        items=producttest.cart()

        try:
            assert int(items) == 1 , "Cart is empty"
        
        except AssertionError:

            folder=os.path.join("Screenshots","Cart")

            os.makedirs(folder,exist_ok=True)
            logged_In.save_screenshot(f"{folder}//cartfailed.png")

            raise
        
        producttest.buynowbtn()


            