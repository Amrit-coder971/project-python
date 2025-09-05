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

# Click on the search result link
driver.find_element(By.PARTIAL_LINK_TEXT, 'Daraz.com.np').click()
time.sleep(5)

# Find the search input field on Daraz.com
search = driver.find_element(By.NAME, 'q')
search.send_keys("iPhone 14 Pro Max price in Nepal")
search.send_keys(Keys.RETURN)
time.sleep(5)

# Click on a product link (assuming it's the first result)
driver.find_element(By.CSS_SELECTOR, '.c3e8SH').click()  # Using a CSS selector to locate the product link
time.sleep(5)

# Add the product to the cart (assuming the button is clickable)
driver.find_element(By.XPATH, "//button[contains(text(),'Add to Cart')]").click()
time.sleep(10)

# Fill in the username (assuming the field is visible)
username = driver.find_element(By.XPATH, '//input[@name="username"]')
username.send_keys('cb2etyi13fgj@gmail.com')

# You can add more code here to fill in the password and complete the login or registration process

# Close the browser
driver.quit()