from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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

    icecream_counter = (
        By.XPATH,
        "//div[contains(text(),'Helado')]/following::div[@class='counter-value'][1]"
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

    def get_comment(self):
        return self.driver.find_element(
            *self.comment_field
        ).get_attribute("value")

    def activate_blanket(self):
        element = WebDriverWait(
            self.driver,
            10
        ).until(
            EC.element_to_be_clickable(
                self.blanket_switch
            )
        )

        print("ANTES:", element.get_attribute("class"))

        element.click()

        print("DESPUÉS:", element.get_attribute("class"))

    def is_blanket_activated(self):
        checkbox = self.driver.find_element(
            By.XPATH,
            "//div[text()='Manta y pañuelos']/ancestor::div[contains(@class,'r-sw-container')]//input"
        )

        return checkbox.is_selected()
    
    def add_icecream(self):
        self.driver.find_element(*self.icecream_plus).click()

    def click_reserve_button(self):
        self.driver.find_element(*self.reserve_button).click()

    def get_icecream_count(self):
        return self.driver.find_element(
            *self.icecream_counter
        ).text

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

    def is_add_card_button_enabled(self):
        return WebDriverWait(
            self.driver,
            10
        ).until(
            EC.element_to_be_clickable(
                self.add_card_button
            )
        )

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
        comfort = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.comfort_tariff
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            comfort
        )

        comfort.click()

    def is_comfort_selected(self):
        return self.driver.find_element(
            *self.active_comfort
        ).is_displayed()

    def get_phone_number(self):
        return self.driver.find_element(
            *self.phone_input
        ).get_attribute("value")

    def prepare_comfort_order(self, from_address, to_address):
        self.set_route(
            from_address,
            to_address
        )

        self.click_order_taxi()

        self.select_comfort()