import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

@pytest.fixture()
def browser():
    options = webdriver.ChromeOptions()
    # options.page_load_strategy = "eager"
    options.add_argument("--incognito")
    service = Service(executable_path=ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()
    browser.implicitly_wait(3)
    yield browser
    browser.close()

def test_open_s6(browser):
    browser.get("https://demoblaze.com")
    galaxy_s6 = browser.find_element(By.XPATH, "//a[text()='Samsung galaxy s6']")
    galaxy_s6.click()
    galaxy_s6_title = browser.find_element(By.XPATH, "//h2[@class='name']")
    assert galaxy_s6_title.text == "Samsung galaxy s6", "Ошибка в проверке!"

def test_open_monitor(browser):
    browser.get("https://demoblaze.com")
    monitors = browser.find_element(By.XPATH, "//a[text()='Monitors']")
    monitors.click()
    time.sleep(3) # без него не робит тк сайт гавна
    mon_1 = browser.find_element(By.XPATH, "(//h4[@class='card-title'])[1]").text
    mon_2 = browser.find_element(By.XPATH, "(//h4[@class='card-title'])[2]").text
    monitorss = browser.find_elements(By.CSS_SELECTOR, ".card")
    assert len(monitorss) == 2
    assert mon_1 == "Apple monitor 24"
    assert mon_2 == "ASUS Full HD"



