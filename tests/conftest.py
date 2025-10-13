import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="session")
def driver():
    # options.add_argument("--headless")  # comment out if you want visible browser
    serv_obj = Service("C:/BrowserDrivers/chromedriver.exe")
    driver = webdriver.Chrome(service=serv_obj)
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
