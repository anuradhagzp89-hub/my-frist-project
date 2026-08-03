from selenium.webdriver.common.by import By

class cartpage:
    cart_item = (By.CLASS_NAME,"inventory_item_price")


    def __init__(self,driver):
        self.driver=driver

    def get_cart_item_text(self):
        return self.driver.find_element(*self.cart_item).text
    