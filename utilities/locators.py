from selenium.webdriver.common.by import By

class SabyMainPageLocators:
    contacts_button = (By.XPATH, "//*[text()='Блог']/../..//*[text()='Контакты']")
    details_button = (By.XPATH, "//*[contains(text(), 'офисов в регионе')]")

class SabyContactsPageLocators:
    tensor_banner = (By.XPATH, "//*[contains(@class, 'pl-xm-0')]//*[contains(@class, 'logo-tensor')]")
    curr_region_button = (By.XPATH, "//*[contains(@class, 'sbis_ru-Region-Chooser ml-16')]/span")
    list_of_partners = (By.XPATH, "//*[@data-qa='item']")
    another_region_button = (By.XPATH, "//*[@title='Камчатский край']/span")

class TensorMainPageLocators:
    power_in_people_banner = (By.XPATH, "//*[text()='Сила в людях']")
    details_button = (By.XPATH, "//*[text()='Сила в людях']/..//*[text()='Подробнее']")

class TensorAboutPageLocators:
    timeline_images = (By.XPATH, "//*[@class='s-Grid-container']//*[contains(@class, 'block3')]//img")
