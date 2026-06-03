import time
from selenium import webdriver
from Pages.loginpage import LoginPage
import pytest

@pytest.fixture
def driver():
    
    driver = webdriver.Chrome()
    driver. maximize_window
    driver.get("https://www.saucedemo.com/")

    yield driver

    driver.quit()

def test_valid_login(driver):

    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    
    login = LoginPage(driver)

    login.enter_username("qwertyu")
    login.enter_password("123456789")
    login.click_login()
    assert  driver.current_url == "https://www.saucedemo.com/"

    time.sleep(20)
    driver.quit()