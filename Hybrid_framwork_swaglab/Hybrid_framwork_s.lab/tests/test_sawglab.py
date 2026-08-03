import pytest
from pages.login_page import LoginPage
from pages.home_page import homePage 
from pages.cart_page import cartpage
from utils.read_config import read_config
from utils.logger import get_logger

import time

@pytest.mark.usefixtures("setup")
class TestSwagLabs:
    
    def test_login_add_to_cart_logout(self):

        config = read_config()
        logger = get_logger()

        self.driver.implicitly_wait(10)
        # Login
        login_page = LoginPage(self.driver)
        login_page.login(config["username"], config["password"])
        logger.info("Logged in Successfully")

        time.sleep(30)

        # Add product to cart
        home_page = homePage(self.driver)
        home_page.add_item_to_cart()
        home_page.open_cart()
        logger.info("Item addded to cart")

        time.sleep(10)

        # Validate Cart
        cart_page = cartpage(self.driver)
        item_name = cart_page.get_cart_item_text()
        logger.info(f"Cart contains item : {item_name}")
        assert item_name != "", "Cart is empty"

        # time.sleep(5)

        time.sleep(5)
        # Logout
        home_page.logout()
        logger.info("Logged Out Successfully")