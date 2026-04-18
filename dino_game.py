from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--mute-audio")
    options.add_argument("--disable-infobars")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver

def open_dino_game(driver):
    driver.get("https://chromedino.com")
    time.sleep(3)
    body = driver.find_element("tag name", "body")
    body.click()
    print("Game opened!")
    return body

if __name__ == "__main__":
    driver = create_driver()
    body = open_dino_game(driver)
    time.sleep(5)
    driver.quit()
    print("Done!")