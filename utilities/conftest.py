import pytest
from selenium import webdriver

@pytest.fixture(scope="session")
def browser():
    driver = webdriver.Edge()
    driver.maximize_window()
    yield
    driver.quit()