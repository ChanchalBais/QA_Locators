import pytest 
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import  expected_conditions as EC


URL="http://uitestingplayground.com/dynamicid"
button=(By.XPATH,"//button[normalize-space()='Button with Dynamic ID']")
button_CSS=(By.CSS_SELECTOR,"button.btn-primary")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_dynamic_button(driver):
    driver.get(URL)
    wait=WebDriverWait(driver,10)
    button_el=wait.until(EC.element_to_be_clickable(button))
    button_el.click()
        