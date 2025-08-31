from pages.base_page import BasePage
from pages.saby_contacts_page import SabyContactsPage
from utilities.locators import SabyMainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SabyMainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_contacts_button(self):
        self.click(SabyMainPageLocators.contacts_button)

    def click_details_button(self):
        self.click(SabyMainPageLocators.details_button)
        return SabyContactsPage(self.driver)

    def wait_until_details_button_is_displayed(self):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(
            (SabyMainPageLocators.details_button)))
