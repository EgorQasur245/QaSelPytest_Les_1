import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture()
def browser():
    options = webdriver.ChromeOptions()
    # options.page_load_strategy = "eager"
    options.add_argument("--incognito")
    options.add_argument("--headless")
    service = Service(executable_path=ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()
    browser.implicitly_wait(3)
    yield browser
    browser.close()

@pytest.fixture()
def set_up():
    print("Вход в систему выполнен")
    yield
    print("Выход из системы")

# @pytest.fixture(scope="module")
@pytest.fixture(scope="function")
def some():
    print("Начало")
    yield
    print("Конец")