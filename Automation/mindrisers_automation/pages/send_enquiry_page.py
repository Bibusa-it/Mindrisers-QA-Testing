from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage


class SendEnquiryPage(BasePage):
    PAGE_PATH = "/online-admission"

    FORM = (By.CSS_SELECTOR, "#admission-form")

    FULL_NAME_FIELD = (By.CSS_SELECTOR, 'input[name="full_name"]')
    EMAIL_FIELD = (By.CSS_SELECTOR, 'input[name="email"]')
    MOBILE_FIELD = (By.CSS_SELECTOR, 'input[name="mobile_no"]')
    COLLEGE_FIELD = (By.CSS_SELECTOR, 'input[name="college"]')

    QUALIFICATION_DD = (By.CSS_SELECTOR, 'select[name="qualification"]')
    COURSE_DD = (By.CSS_SELECTOR, 'select[name="course"]')
    SCHEDULE_DD = (By.CSS_SELECTOR, 'select[name="shedule"]')

    INTERNSHIP_YES = (By.CSS_SELECTOR, "#remarks-yes")
    INTERNSHIP_NO = (By.CSS_SELECTOR, "#remarks-no")

    QUERIES_FIELD = (By.CSS_SELECTOR, 'textarea[name="question"]')

    SUBMIT_BTN = (By.CSS_SELECTOR, 'button[type="submit"]')

    FOOTER = (By.TAG_NAME, "footer")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def scroll_to_form(self):
        form = self.find_element(self.FORM)
        self.driver.execute_script("""arguments[0].scrollIntoView({behavior:'smooth',block:'start'});""", form)
        self.pause(2)

    def fill_form(
        self,
        full_name="",
        email="",
        mobile="",
        college="",
        qualification=None,
        course=None,
        schedule=None,
        queries=""
    ):
        self.scroll_to_form()
        if full_name:
            field = self.find_element(self.FULL_NAME_FIELD)
            field.clear()
            field.send_keys(full_name)
        if email:
            field = self.find_element(self.EMAIL_FIELD)
            field.clear()
            field.send_keys(email)
        if mobile:
            field = self.find_element(self.MOBILE_FIELD)
            field.clear()
            field.send_keys(mobile)
        if college:
            field = self.find_element(self.COLLEGE_FIELD)
            field.clear()
            field.send_keys(college)

        if qualification:
            dropdown = self.find_element(self.QUALIFICATION_DD)
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",dropdown)
            dropdown.click()
            self.pause(1)
            Select(dropdown).select_by_visible_text(qualification)
            self.pause(1)
        if course:
            dropdown = self.find_element(self.COURSE_DD)
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",dropdown)
            dropdown.click()
            self.pause(1)
            Select(dropdown).select_by_visible_text(course)
            self.pause(1)
        if schedule:
            dropdown = self.find_element(self.SCHEDULE_DD)
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",dropdown)
            dropdown.click()
            self.pause(1)
            Select(dropdown).select_by_visible_text(schedule)
            self.pause(1)
        if queries:
            field = self.find_element(self.QUERIES_FIELD)
            field.clear()
            field.send_keys(queries)

    def choose_internship(self, wants_internship=True):
        radio = self.find_element(self.INTERNSHIP_YES if wants_internship else self.INTERNSHIP_NO)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",radio)
        self.pause(1)
        radio.click()
        self.pause(1)

    def submit(self):
        button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.SUBMIT_BTN))
        self.driver.execute_script("""arguments[0].scrollIntoView({behavior:'smooth',block:'center'});""", button)
        self.pause(1)
        button.click()

    def scroll_to_footer(self):
        footer = self.find_element(self.FOOTER)
        self.driver.execute_script("""arguments[0].scrollIntoView({behavior:'smooth',block:'center'});""", footer)
        self.pause(2)