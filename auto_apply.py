from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def auto_apply(link):

    driver = webdriver.Chrome()
    driver.get(link)

    time.sleep(5)

    try:
        driver.find_element(By.XPATH, "//button").click()
    except:
        print("Apply button not found")

    return driver