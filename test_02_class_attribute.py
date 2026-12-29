import pytest
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL="http://uitestingplayground.com/classattr"
# primary_button=(By.CSS_SELECTOR,"button.btn-primary")
primary_button=(By.XPATH,"//button[contains(concat(' ',normalize-space(@class),' '),'btn-primary ')]")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_class_attribute(driver):
   
    driver.get(URL)   
    wait=WebDriverWait(driver,10)
    button=wait.until(EC.element_to_be_clickable(primary_button))
    button.click()
    logging.info("clicked on primary button")
    alert_element=wait.until(EC.alert_is_present())
    
    assert alert_element.text=="Primary button pressed"
    alert_element.accept()
