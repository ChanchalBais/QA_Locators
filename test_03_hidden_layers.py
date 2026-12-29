import pytest
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

URL="http://uitestingplayground.com/hiddenlayers"
GREEN_BUTTON=(By.CSS_SELECTOR,"button.btn-success")
BLUE_BUTTON=(By.CSS_SELECTOR,"button.btn-primary")

@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_hidden_layers(driver):
    driver.get(URL)
    wait=WebDriverWait(driver,10)
    green_button=wait.until(EC.element_to_be_clickable(GREEN_BUTTON))
    green_button.click()
    wait.until(EC.element_to_be_clickable(BLUE_BUTTON))
    with pytest.raises(ElementClickInterceptedException):
        green_button.click()

