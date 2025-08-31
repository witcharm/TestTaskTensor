from pages.base_page import BasePage
from pages.tensor_about_page import TensorAboutPage
from utilities.locators import TensorMainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TensorMainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_details_button(self):
        self.click(TensorMainPageLocators.details_button)
        return TensorAboutPage(self.driver)

    #Метод добавляет время ожидания, чтобы сайт успел прогрузить элементы
    def wait_until_power_in_people_banner_is_displayed(self):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(
            (TensorMainPageLocators.power_in_people_banner)))

    def is_power_in_people_banner_existing(self):
        return self.find(*TensorMainPageLocators.power_in_people_banner).is_displayed()
