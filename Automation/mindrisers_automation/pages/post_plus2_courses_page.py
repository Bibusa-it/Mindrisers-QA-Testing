from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class PostPlus2CoursesPage(BasePage):

    PAGE_PATH = "/after+2-courses"

    COURSE_CARD = (By.CSS_SELECTOR, "ul.grid > li > a")
    COURSE_TITLE = (By.CSS_SELECTOR, "ul.grid > li > a > h3")
    COURSE_IMAGE = (By.CSS_SELECTOR, "ul.grid > li > a > img")
    COURSE_DURATION = (By.CSS_SELECTOR, "ul.grid > li > a > p.header-space-xs")
    LEARN_MORE_BTN = (By.CSS_SELECTOR, "ul.grid > li > a div.btn-gray")
    GET_ADMISSION = (By.XPATH, "//a[@href='/online-admission']")
    SEND_ENQUIRY = (By.XPATH, "//a[@href='#quick-enquiry']")

    ENQUIRY_FORM = (By.CSS_SELECTOR, "form#quick-enquiry")
    NAME_FIELD = (By.CSS_SELECTOR, 'input[name="name"]')
    EMAIL_FIELD = (By.CSS_SELECTOR, 'input[name="email"]')
    MOBILE_FIELD = (By.CSS_SELECTOR, 'input[name="mobile_no"]')
    SUBJECT_FIELD = (By.CSS_SELECTOR, 'input[name="subject"]')
    COURSE_DROPDOWN = (By.CSS_SELECTOR, "select")
    MESSAGE_FIELD = (By.CSS_SELECTOR, 'textarea[name="message"]')
    SUBMIT_BTN = (By.XPATH,"//button[contains(text(),'Submit Enquiry')]")
    SUCCESS_MESSAGE = (By.XPATH,"//p[contains(text(),'Your form has been submitted successfully')]")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def get_course_cards(self):
        return self.find_elements(self.COURSE_CARD)

    def scroll_to_courses(self):
        cards = self.find_element(self.COURSE_CARD)
        self.scroll_to(cards)
        self.pause(2)

    def click_learn_more(self):
        button = self.find_clickable(self.LEARN_MORE_BTN)
        self.scroll_to(button)
        self.pause(2)
        self.driver.execute_script("arguments[0].click();", button)
        self.pause(2)

    def click_send_enquiry(self):
        button = self.find_clickable(self.SEND_ENQUIRY)
        self.scroll_to(button)
        self.pause(2)
        self.driver.execute_script("arguments[0].click();", button)
        self.pause(2)

    def click_get_admission(self):
        button = self.find_clickable(self.GET_ADMISSION)
        self.scroll_to(button)
        self.pause(2)
        self.driver.execute_script("arguments[0].click();", button)
        self.pause(2)

    def scroll_to_form(self):
        form = self.find_element(self.ENQUIRY_FORM)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth',block:'center'});", form)
        self.pause(2)

    def fill_enquiry_form(self, name="", email="", mobile="", subject="", message=""):
        self.scroll_to_form()
        self.find_element(self.NAME_FIELD).clear()
        self.find_element(self.NAME_FIELD).send_keys(name)
        self.find_element(self.EMAIL_FIELD).clear()
        self.find_element(self.EMAIL_FIELD).send_keys(email)
        self.find_element(self.MOBILE_FIELD).clear()
        self.find_element(self.MOBILE_FIELD).send_keys(mobile)
        self.find_element(self.SUBJECT_FIELD).clear()
        self.find_element(self.SUBJECT_FIELD).send_keys(subject)
        Select(self.find_element(self.COURSE_DROPDOWN)).select_by_index(1)
        self.find_element(self.MESSAGE_FIELD).clear()
        self.find_element(self.MESSAGE_FIELD).send_keys(message)

    def submit_enquiry(self):
        button = self.find_element(self.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", button)
