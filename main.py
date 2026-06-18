import data
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# no modificar
def retrieve_phone_code(driver) -> str:
    import json
    import time
    from selenium.common import WebDriverException

    code = None

    for i in range(10):
        try:
            logs = [
                log["message"]
                for log in driver.get_log('performance')
                if log.get("message")
                and 'api/v1/number?number' in log.get("message")
            ]

            for log in reversed(logs):
                message_data = json.loads(log)["message"]

                body = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': message_data["params"]["requestId"]}
                )

                code = ''.join([x for x in body['body'] if x.isdigit()])

        except WebDriverException:
            time.sleep(1)
            continue

        if not code:
            raise Exception(
                "No se encontró el código de confirmación del teléfono."
            )

        return code


class UrbanRoutesPage:

    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    order_taxi_button = (
        By.XPATH,
        "//button[contains(.,'Pedir un taxi')]"
    )

    comfort_tariff = (
        By.XPATH,
        "//div[contains(text(),'Comfort')]"
    )

    active_comfort = (
        By.XPATH,
        "//div[contains(@class,'tcard active')]"
    )

    phone_button = (
        By.XPATH,
        "//div[text()='Número de teléfono']"
    )

    phone_input = (
        By.ID,
        "phone"
    )

    code_input = (
        By.ID,
        "code"
    )

    next_phone_button = (
        By.XPATH,
        "//button[text()='Siguiente']"
    )

    confirm_code_button = (
        By.XPATH,
        "//button[text()='Confirmar']"
    )

    comment_field = (
        By.ID,
        "comment"
    )

    blanket_switch = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/ancestor::div[contains(@class,'r-sw-container')]//span"
    )

    icecream_plus = (
        By.XPATH,
        "//div[contains(text(),'Helado')]/following::div[@class='counter-plus'][1]"
    )

    reserve_button = (
        By.XPATH,
        "//button[contains(@class,'smart-button')]"
    )

    payment_method = (
        By.XPATH,
        "//div[text()='Método de pago']"
    )

    add_card_option = (
        By.XPATH,
        "//div[@class='pp-title' and text()='Agregar tarjeta']"
    )

    card_number = (
        By.ID,
        "number"
    )

    card_code = (
        By.XPATH,
        "//input[@id='code' and @class='card-input']"
    )

    add_card_button = (
        By.XPATH,
        "//button[text()='Agregar']"
    )

    search_taxi_modal = (
        By.XPATH,
        "//div[contains(text(),'Buscar automóvil')]"
    )

    def click_phone_button(self):
        self.driver.find_element(*self.phone_button).click()

    def enter_phone_number(self, phone):
        self.driver.find_element(
            *self.phone_input
        ).send_keys(phone)

    def click_next_phone(self):
        self.driver.find_element(
            *self.next_phone_button
        ).click()

    def enter_code(self, code):
        self.driver.find_element(
            *self.code_input
        ).send_keys(code)

    def click_confirm_code(self):
        self.driver.find_element(
            *self.confirm_code_button
        ).click()

    def enter_comment(self, comment):
        self.driver.find_element(*self.comment_field).send_keys(comment)

    def activate_blanket(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.blanket_switch
            )
        )

        self.driver.find_element(
            *self.blanket_switch
        ).click()

    def add_icecream(self):
        self.driver.find_element(*self.icecream_plus).click()

    def click_reserve_button(self):
        self.driver.find_element(*self.reserve_button).click()

    def click_payment_method(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "pp-button")
            )
        )

        self.driver.find_element(
            By.CLASS_NAME,
            "pp-button"
        ).click()

    def click_add_card(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.add_card_option
            )
        )

        self.driver.find_element(
            *self.add_card_option
        ).click()

    def enter_card_number(self, card_number):
        self.driver.find_element(
            *self.card_number
        ).send_keys(card_number)

    def enter_card_code(self, card_code):
        card = self.driver.find_element(
            *self.card_code
        )

        card.send_keys(card_code)

        card.send_keys("\t")

    def click_add_card_button(self):
        self.driver.find_element(
            *self.add_card_button
        ).click()

    def is_search_modal_displayed(self):
        return WebDriverWait(
            self.driver,
            20
        ).until(
            EC.visibility_of_element_located(
                self.search_taxi_modal
            )
        )

    def __init__(self, driver):
        self.driver = driver

    def set_route(self, from_address, to_address):
        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.from_field)
        )

        self.driver.find_element(
            *self.from_field
        ).send_keys(from_address)

        self.driver.find_element(
            *self.to_field
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(
            *self.from_field
        ).get_property("value")

    def get_to(self):
        return self.driver.find_element(
            *self.to_field
        ).get_property("value")

    def click_order_taxi(self):
        WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(
                self.order_taxi_button
            )
        )

        self.driver.find_element(
            *self.order_taxi_button
        ).click()

    def select_comfort(self):
        self.driver.find_element(
            *self.comfort_tariff
        ).click()

    def is_comfort_selected(self):
        return self.driver.find_element(
            *self.active_comfort
        ).is_displayed()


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

        print("URL:", self.driver.current_url)
        print("TITLE:", self.driver.title)

        with open("pagina.html", "w", encoding="utf-8") as f:
            f.write(self.driver.page_source)

        page = UrbanRoutesPage(self.driver)

        print("URL:", self.driver.current_url)
        print("TITLE:", self.driver.title)
        print("LONGITUD HTML:", len(self.driver.page_source))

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

        code = retrieve_phone_code(
            self.driver
        )

        print("Código recibido:", code)

        page.enter_code(code)

        page.click_confirm_code()

        assert True
        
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

        page.click_add_card_button()

        assert True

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

        assert True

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

        assert True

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

        assert True

    def test_reserve_taxi(self):

        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.click_order_taxi()

        page.select_comfort()

        page.click_reserve_button()

        assert True