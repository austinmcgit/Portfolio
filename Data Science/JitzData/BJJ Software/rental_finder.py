'''
AirBNB, VRBO, Zillow, StreetSmart Rental Property Finder
Use Zillow and StreetSmart to find properties
Compare rates from similar properties in ABNB and VRBO
    Similar locations, beds, baths, sqft, history
'''

from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd

def start_driver():
    driver = webdriver.Chrome(ChromeDriverManager().install())
    return driver

def search_area(driver, area):
    search_bar = driver.find_element(By.XPATH, "/html/body/div[2]/div[1]/div/div[2]/div/button")
    search_bar.send_keys(area).click()

if __name__ == '__main__':
    url = "https://www.streeteasy.com/"
    driver = start_driver()
    driver.get(url)
    search_area(driver, 'Myrtle Beach, SC')

