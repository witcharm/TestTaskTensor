import pytest
from time import sleep
from selenium import webdriver
from pages.saby_main_page import SabyMainPage
from pages.saby_contacts_page import SabyContactsPage


class Tests:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        yield
        self.driver.quit()

    def test_curr_info_correct(self):
        self.driver.get("https://saby.ru")
        saby_main_page = SabyMainPage(self.driver)
        saby_main_page.click_contacts_button()
        saby_main_page.wait_until_details_button_is_displayed()
        saby_main_page.click_details_button()

        saby_contacts_page = SabyContactsPage(self.driver)
        assert (saby_contacts_page.is_region_correct('Ярославская обл.') and
                saby_contacts_page.is_list_of_partners_displayed())

    def test_changed_region_info_correct(self):
        self.driver.get("https://saby.ru/contacts")
        saby_contacts_page = SabyContactsPage(self.driver)
        prev_list_of_partners = saby_contacts_page.get_list_of_partners()
        saby_contacts_page.click_curr_region_button()
        saby_contacts_page.wait_until_another_region_button_is_displayed()
        saby_contacts_page.click_another_region_button()

        sleep(0.5)
        new_list_of_partners = saby_contacts_page.get_list_of_partners()
        assert (saby_contacts_page.is_region_correct('Камчатский край') and
                prev_list_of_partners != new_list_of_partners and
                self.driver.current_url == 'https://saby.ru/contacts/41-kamchatskij-kraj?tab=clients' and
                self.driver.title == 'Saby Контакты — Камчатский край')
