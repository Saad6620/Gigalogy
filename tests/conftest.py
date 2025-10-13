import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
<<<<<<< HEAD
=======
from webdriver_manager.chrome import ChromeDriverManager
>>>>>>> 1f22fb2 (Other artifacts added)


@pytest.fixture(scope="session")
def driver():
<<<<<<< HEAD
    # options.add_argument("--headless")  # comment out if you want visible browser
    serv_obj = Service("C:/BrowserDrivers/chromedriver.exe")
    driver = webdriver.Chrome(service=serv_obj)
    driver.maximize_window()
=======
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--headless")  # Remove if you want to see browser actions
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
>>>>>>> 1f22fb2 (Other artifacts added)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
