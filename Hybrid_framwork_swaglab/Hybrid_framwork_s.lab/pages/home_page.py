from selenium.webdriver.common.by import By
import time
class homePage:
    add_to_cart_btn = (By.XPATH, "(//button[contains(text(),'ADD TO CART')])[1]")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    menu_btn = (By.CLASS_NAME, "bm-burger-button")
    logout_link = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver

    def add_item_to_cart(self):
        self.driver.find_element(*self.add_to_cart_btn).click()


    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def logout(self):
        self.driver.find_element(*self.menu_btn).click()
        time.sleep(5)
        self.driver.find_element(*self.logout_link).click()