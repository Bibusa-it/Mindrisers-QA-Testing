from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ContactUsPage(BasePage):

    PAGE_PATH = "/contact-us"

    NAME_FIELD    = (By.CSS_SELECTOR, 'input[name="name"]')
    EMAIL_FIELD   = (By.CSS_SELECTOR, 'input[name="email"]')
    PHONE_FIELD   = (By.CSS_SELECTOR, 'input[name="mobile_no"]')
    MESSAGE_FIELD = (By.CSS_SELECTOR, 'textarea[name="message"]')
    SUBMIT_BTN    = (By.CSS_SELECTOR, ".btn-secondary-simple")

    ADDRESS       = (By.CSS_SELECTOR, ".contact-us p.font-medium")
    MAP           = (By.CSS_SELECTOR, ".section-wrapper-m iframe")
    FOOTER        = (By.TAG_NAME, "footer")

    FACEBOOK      = (By.CSS_SELECTOR, "a[href*='facebook']")
    INSTAGRAM     = (By.CSS_SELECTOR, "a[href*='instagram']")
    LINKEDIN      = (By.CSS_SELECTOR, "a[href*='linkedin']")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def smooth_scroll_to(self, locator):
        element = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("""const y = arguments[0].getBoundingClientRect().top + window.pageYOffset - 100;window.scrollTo({ top: y, behavior: 'smooth' });""", element)
        self.pause(2)

    def fill_form(self, name="", email="", phone="", message=""):
        if name:
            field = self.find_element(self.NAME_FIELD)
            field.clear()
            field.send_keys(name)

        if email:
            field = self.find_element(self.EMAIL_FIELD)
            field.clear()
            field.send_keys(email)

        if phone:
            field = self.find_element(self.PHONE_FIELD)
            field.clear()
            field.send_keys(phone)

        if message:
            field = self.find_element(self.MESSAGE_FIELD)
            field.clear()
            field.send_keys(message)

    def submit(self):
        self.smooth_scroll_to(self.SUBMIT_BTN)
        button = self.find_element(self.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].click();", button)
        self.pause(2)

    def contact_form_displayed(self):
        return (
            self.is_visible(self.NAME_FIELD)
            and self.is_visible(self.EMAIL_FIELD)
            and self.is_visible(self.PHONE_FIELD)
            and self.is_visible(self.MESSAGE_FIELD)
            and self.is_visible(self.SUBMIT_BTN)
        )

    def contact_information_displayed(self):
        return self.is_visible(self.ADDRESS)

    def google_map_displayed(self):
        return self.is_visible(self.MAP)

    def clear_form(self):
        self.find_element(self.NAME_FIELD).clear()
        self.find_element(self.EMAIL_FIELD).clear()
        self.find_element(self.PHONE_FIELD).clear()
        self.find_element(self.MESSAGE_FIELD).clear()

    def click_social_link(self, locator):
        icon = self.find_clickable(locator)
        self.smooth_scroll_to(locator)
        old = self.driver.current_window_handle
        self.driver.execute_script("arguments[0].click();", icon)
        self.pause(2)
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])
        return old
