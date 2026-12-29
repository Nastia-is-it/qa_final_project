from .base_page import BasePage
from selenium.webdriver.common.by import By


class ProductPage(BasePage):
    ADD_TO_BASKET_BUTTON = (By.CSS_SELECTOR, "button.btn-add-to-basket")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product_main .price_color")

    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")
    SUCCESS_PRODUCT_NAME = (By.CSS_SELECTOR, ".alert-success strong")

    BASKET_TOTAL_MESSAGE = (By.CSS_SELECTOR, ".alert-info")
    BASKET_TOTAL_PRICE = (By.CSS_SELECTOR, ".alert-info strong")

    def add_to_basket(self):
        button = self.browser.find_element(*self.ADD_TO_BASKET_BUTTON)
        button.click()

    # Возвращают данные со страницы
    def get_product_name(self):
        return self.browser.find_element(*self.PRODUCT_NAME).text.strip()

    def get_product_price(self):
        return self.browser.find_element(*self.PRODUCT_PRICE).text.strip()

    def get_message_product_name(self):
        return self.browser.find_element(*self.SUCCESS_PRODUCT_NAME).text.strip()

    def get_basket_total_price(self):
        return self.browser.find_element(*self.BASKET_TOTAL_PRICE).text.strip()

    # Проверки принимают ожидаемые значения аргументами
    def should_be_product_added_message(self):
        assert self.is_element_present(*self.SUCCESS_MESSAGE), \
            "Сообщение об успешном добавлении товара в корзину не появилось"

    def should_be_same_product_name_in_message(self, product_name):
        message_name = self.get_message_product_name()
        assert message_name == product_name, \
            f"Название в сообщении '{message_name}' не совпадает с товаром '{product_name}'"

    def should_be_basket_total_message(self):
        assert self.is_element_present(*self.BASKET_TOTAL_MESSAGE), \
            "Сообщение со стоимостью корзины не появилось"

    def should_be_basket_price_equal_product_price(self, product_price):
        basket_price = self.get_basket_total_price()
        assert basket_price == product_price, \
            f"Стоимость корзины '{basket_price}' не совпадает с ценой товара '{product_price}'"