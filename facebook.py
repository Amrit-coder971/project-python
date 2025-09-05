from selenium import webdriver
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import pyautogui

# Initialize the Chrome driver using undetected_chromedriver
driver = webdriver.Chrome()

# Navigate to Google
driver.get("https://www.google.com")
time.sleep(5)

# Find the search input field and enter the URL you want to search
search = driver.find_element(By.NAME, 'q')  # Using name attribute to locate the search field
search.send_keys('site:daraz.com.np')
search.send_keys(Keys.RETURN)
time.sleep(5)
