import pytest
from selenium import webdriver

def get_Driver(browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise Exception(f"Browser {browser} not supported")
    return driver