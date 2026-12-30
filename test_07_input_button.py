import pytest
from selenium import webdriver
from selenium .webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


URL="http://uitestingplayground.com/"
link=(By.LINK_TEXT,"Text Input")
input_box=(By.ID,"newButtonName")
update_button=(By.ID,"updatingButton")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_input_button(driver):
    driver.get(URL)
    wait=WebDriverWait(driver,10)
    link_el=wait.until(EC.element_to_be_clickable(link))
    link_el.click()
    input_box=wait.until(EC.element_to_be_clickable(input_box))
    input_box.send_keys("INput")
    assert wait.until(EC.text_to_be_present_in_element(input_box,"INput"))
    


