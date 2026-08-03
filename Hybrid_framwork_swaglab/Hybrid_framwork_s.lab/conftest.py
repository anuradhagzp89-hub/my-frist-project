import pytest
from utils.base_driver import get_Driver
from utils.read_config import read_config

@pytest.fixture(scope="class")
def setup(request):
    config = read_config()
    driver = get_Driver(config["browser"])
    driver.get(config["baseURL"])
    request.cls.driver = driver

    yield 

    driver.quit()