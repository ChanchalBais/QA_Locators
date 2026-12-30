import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL="http://uitestingplayground.com/ajax"
button=(By.XPATH,"//button[normalize-space()='Button Triggering AJAX Request']")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_ajax(driver):
    driver.get(URL)
    wait=WebDriverWait(driver,20)
    button_el=wait.until(EC.element_to_be_clickable(button))
    button_el.click()
    assert button_el.text=="Button Triggering AJAX Request"