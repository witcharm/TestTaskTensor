from pages.base_page import BasePage
from utilities.locators import TensorAboutPageLocators


class TensorAboutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def is_timeline_images_size_equals(self):
        images = self.find_all(*TensorAboutPageLocators.timeline_images)
        if not images:
            return False
        reference_size = images[0].size
        for image in images[1:]:
            if image.size != reference_size:
                return False
        return True
