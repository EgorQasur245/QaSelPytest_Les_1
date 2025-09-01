from selenium.webdriver.common.by import By
class ProductPage:

    def __init__(self,browser):
        self.browser = browser

    def check_title_is(self, title):
        page_galaxy_s6_title = self.browser.find_element(By.XPATH, "//h2[@class='name']")
        assert page_galaxy_s6_title.text == title, "Ошибка в проверке!"