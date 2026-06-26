import data

from helpers import retrieve_phone_code
from pages import UrbanRoutesPage

from selenium import webdriver


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options

        options = Options()

        options.set_capability(
            "goog:loggingPrefs",
            {"performance": "ALL"}
        )

        service = Service(
            r"C:\WebDriver\chromedriver.exe"
        )

        cls.driver = webdriver.Chrome(
            service=service,
            options=options
        )

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        assert page.get_from() == data.address_from

    def test_select_comfort(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        assert page.is_comfort_selected()

    def test_fill_phone(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.click_phone_button()

        page.enter_phone_number(
            data.phone_number
        )

        page.click_next_phone()

        code = retrieve_phone_code(self.driver)

        page.enter_code(code)

        page.click_confirm_code()

        assert page.get_phone_number() == data.phone_number

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

    def test_add_credit_card(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.click_payment_method()

        page.click_add_card()

        page.enter_card_number(
            data.card_number
        )

        page.enter_card_code(
            data.card_code
        )

        assert page.is_add_card_button_enabled()


    def test_driver_message(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.enter_comment(
            data.message_for_driver
        )

        assert page.get_comment() == data.message_for_driver

    def test_blanket_and_tissues(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.activate_blanket()

        assert page.is_blanket_activated()

    def test_add_two_icecreams(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.add_icecream()

        page.add_icecream()

        assert page.get_icecream_count() == "2"

    def test_reserve_taxi(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.prepare_comfort_order(
            data.address_from,
            data.address_to
        )

        page.click_reserve_button()

        assert page.is_search_modal_displayed()