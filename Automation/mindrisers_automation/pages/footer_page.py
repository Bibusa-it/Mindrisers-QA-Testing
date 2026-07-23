from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from pages.base_page import BasePage


class FooterPage(BasePage):

    FOOTER = (By.TAG_NAME, "footer")

    OUR_COURSES = (By.XPATH, "//footer//a[@href='/courses']")
    POST_PLUS2_COURSES = (By.XPATH, "//footer//a[@href='/after+2-courses']")
    PLACEMENT_PARTNER = (By.XPATH, "//footer//a[@href='/placement-partner']")
    SUCCESS_STORIES = (By.XPATH, "//footer//a[@href='/success-gallery']")
    BLOGS = (By.XPATH, "//footer//a[@href='/blogs']")

    REQUEST_CERTIFICATE = (By.XPATH, "//footer//a[contains(@href,'certificate/request')]")
    VALIDATE_CERTIFICATE = (By.XPATH, "//footer//a[@href='/certificate/request-new']")

    FACEBOOK = (By.CSS_SELECTOR, "footer a[href*='facebook.com']")
    INSTAGRAM = (By.CSS_SELECTOR, "footer a[href*='instagram.com']")
    LINKEDIN = (By.CSS_SELECTOR, "footer a[href*='linkedin.com']")
    TWITTER_X = (By.CSS_SELECTOR, "footer a[href*='x.com']")
    VIBER = (By.CSS_SELECTOR, "footer a[href*='viber']")

    TERMS_CONDITIONS = (By.XPATH, "//footer//*[contains(text(),'Terms')]")
    COOKIES = (By.XPATH, "//footer//*[contains(text(),'Cookies')]")
    PRIVACY_POLICY = (By.XPATH, "//footer//*[contains(text(),'Privacy')]")

    GET_HERE = (By.CSS_SELECTOR, 'a[href="#forgot-certificate"]')
    GET_CERTIFICATE_EMAIL = (By.NAME, "email")
    GET_CERTIFICATE_COURSE = (By.NAME, "course")
    GET_CERTIFICATE_BUTTON = (By.XPATH,"//button[contains(text(),'Get Certificate Number')]")
    CERTIFICATE_NUMBER = (By.CSS_SELECTOR, "input[name='number']")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(text(),'Search')]")
    DOWNLOAD_CERTIFICATE = (By.XPATH,"//button[contains(.,'Download Certificate')]")

    def scroll_to_footer(self):
        footer = self.find_element(self.FOOTER)
        self.scroll_to(footer)
        return footer

    def click_link(self, locator):
        element = WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();",element)
        self.pause(2)

    def click_social_link(self, locator):
        old_window = self.driver.current_window_handle
        self.click_link(locator)
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.pause(2)
        return old_window

    def open_get_certificate(self):
        self.click_link(self.GET_HERE)
    def fill_get_certificate_form(self, email, course=None):
        email_box = self.find_element(self.GET_CERTIFICATE_EMAIL)
        email_box.clear()
        email_box.send_keys(email)
        if course:
            Select(self.find_element(self.GET_CERTIFICATE_COURSE)).select_by_visible_text(course)

    def submit_get_certificate(self):
        self.click_link(self.GET_CERTIFICATE_BUTTON)

    def validate_certificate(self, number):
        box = self.find_element(self.CERTIFICATE_NUMBER)
        box.clear()
        box.send_keys(number)
        self.click_link(self.SEARCH_BUTTON)
