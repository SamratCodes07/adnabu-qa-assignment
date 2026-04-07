from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 15)

try:
    # open site
    driver.get("https://adnabu-store-assignment1.myshopify.com")

    # login with password
    password = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']")))
    password.send_keys("AdNabuQA")

    login_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
    login_btn.click()

    # wait for page load
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    print("Logged in")

    # go to search results directly (UI search was unstable)
    driver.get("https://adnabu-store-assignment1.myshopify.com/search?q=snowboard")

    # pick first visible product
    products = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@href,'/products/')]")))
    
    for p in products:
        if p.is_displayed():
            p.click()
            break

    # add to cart
    add_btn = wait.until(EC.element_to_be_clickable((By.NAME, "add")))
    add_btn.click()

    print("Product added to cart")

finally:
    driver.quit()