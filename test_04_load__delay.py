import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL="http://uitestingplayground.com"
load_link=(By.LINK_TEXT,"Load Delay")
button=(By.XPATH,"//button[normalize-space()='Button Appearing After Delay']")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_load_delay(driver):
    driver.get(URL)
    wait=WebDriverWait(driver,20)

    wait.until(EC.element_to_be_clickable(load_link)).click()
    button_el=wait.until(EC.element_to_be_clickable(button))

    assert driver.title=="Load Delays"
    button_el.click()