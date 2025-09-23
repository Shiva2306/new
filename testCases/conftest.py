import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def setup():
    # Create Chrome options
    options = Options()
    # options.add_argument("--headless=new")  # uncomment if you want headless

    # Pass Service object instead of raw string
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)
    yield driver
    driver.quit()
