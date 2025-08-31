from pages.base_page import BasePage
from pages.tensor_main_page import TensorMainPage
from utilities.locators import SabyContactsPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SabyContactsPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_tensor_banner(self):
        self.click(SabyContactsPageLocators.tensor_banner)
        return TensorMainPage(self.driver)

    def click_curr_region_button(self):
        self.click(SabyContactsPageLocators.curr_region_button)

    def click_another_region_button(self):
        self.click(SabyContactsPageLocators.another_region_button)

    def is_region_correct(self, region):
        text = self.get_text(SabyContactsPageLocators.curr_region_button)
        print(text)
        if text == region:
            return True
        return False

    def is_list_of_partners_displayed(self):
        partners = self.find_all(*SabyContactsPageLocators.list_of_partners)
        if not partners:
            return False
        return True

    def wait_until_another_region_button_is_displayed(self):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(
            (SabyContactsPageLocators.another_region_button)))

    def get_list_of_partners(self):
        return self.find_all(*SabyContactsPageLocators.list_of_partners)
