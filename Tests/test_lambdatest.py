import time

from pytest_bdd import given, parsers, scenario, then, when
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from Tests import xpaths


@scenario('../Features/LambdaTest.feature', 'Galaxy')
def test_galaxy():
    pass


@scenario('../Features/LambdaTest.feature', 'iPhone')
def test_iphone():
    pass


@given('Open Amazon')
def open_amazon(driver):
    driver.get('https://www.amazon.in/')
    try:
        driver.find_element(By.XPATH, xpaths['continue_button']).click()
    except Exception:
        pass


@when(parsers.parse('I search for "{phrase}"'))
def search(driver, phrase):
    driver.find_element(By.XPATH, xpaths['search_bar']).send_keys(phrase + Keys.ENTER)


@then(parsers.parse('Add the product "{phrase}" to cart'))
def add_to_cart(driver, phrase):
    driver.find_element(By.XPATH, xpaths['add_to_cart'] % phrase).click()
    time.sleep(2)


@then('Open cart')
def open_cart(driver):
    driver.find_element(By.XPATH, xpaths['open_cart']).click()


@then(parsers.parse('Print price of product "{phrase}"'))
def print_price_product(driver, phrase):
    price = driver.find_element(By.XPATH, xpaths['product_price'] % phrase).text
    print(price)
