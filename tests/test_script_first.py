import pytest
from selenium import webdriver
from pages.saby_main_page import SabyMainPage
from pages.saby_contacts_page import SabyContactsPage
from pages.tensor_main_page import TensorMainPage
from pages.tensor_about_page import TensorAboutPage


class Tests:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = webdriver.Edge()
        self.driver.maximize_window()
        yield
        self.driver.quit()

    def test_power_in_people_banner_existence(self):
        self.driver.get("https://saby.ru")
        saby_main_page = SabyMainPage(self.driver)
        saby_main_page.click_contacts_button()
        saby_main_page.wait_until_details_button_is_displayed()
        saby_main_page.click_details_button()

        saby_contacts_page = SabyContactsPage(self.driver)
        saby_contacts_page.click_tensor_banner()
        self.driver.switch_to.window(self.driver.window_handles[1])

        tensor_main_page = TensorMainPage(self.driver)
        tensor_main_page.wait_until_power_in_people_banner_is_displayed()
        assert tensor_main_page.is_power_in_people_banner_existing()

    def test_tensor_about_page_opening(self):
        self.driver.get("https://tensor.ru/")
        tensor_main_page = TensorMainPage(self.driver)
        tensor_main_page.click_details_button()
        self.driver.implicitly_wait(20)
        assert self.driver.current_url == "https://tensor.ru/about"

    def test_timeline_images_size_equality(self):
        self.driver.get("https://tensor.ru/about")
        tensor_about_page = TensorAboutPage(self.driver)
        assert tensor_about_page.is_timeline_images_size_equals()
