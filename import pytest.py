import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver_launcher():
    driver=webdriver.Chrome(options=webdriver.ChromeOptions())
    yield driver
    driver.quit()

def test_class_attribute(driver_launcher):
    driver = driver_launcher
    driver.get("https://www.example.com")   
    driver.maximize_window()
    class_attribute=driver.find_element((By.CSS_SELECTOR,"button.btn-success")).click()
    