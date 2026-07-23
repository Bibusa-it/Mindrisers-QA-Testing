from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AllCoursesPage(BasePage):

    PAGE_PATH       = "/courses"

    COURSE_CARD     = (By.CSS_SELECTOR, "ul.grid > li > a")
    COURSE_TITLE    = (By.CSS_SELECTOR, "ul.grid > li > a > h3")
    COURSE_IMAGE    = (By.CSS_SELECTOR, "ul.grid > li > a > img")
    LEARN_MORE_BTN  = (By.CSS_SELECTOR, "div.btn-gray")
    GET_ADMISSION   = (By.CSS_SELECTOR, "a.btn-simple")
    SEND_ENQUIRY    = (By.CSS_SELECTOR, "a.btn-simple-outline")
    SEARCH_INPUT    = (By.CSS_SELECTOR, 'input[name="searchTerm"]')
    SEARCH_BTN      = (By.XPATH, "//input[@name='searchTerm']/parent::div/following-sibling::button")
    NO_RESULTS_MSG  = (By.XPATH, "//p[contains(.,'course found')]")
    RESULT_SECTION  = (By.XPATH, "//h2[contains(., 'Explore')]")
    FOOTER          = (By.TAG_NAME, "footer")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element)
        self.pause(1)

    def get_course_cards(self):
        return self.find_elements(self.COURSE_CARD)

    def get_course_titles(self):
        return self.find_elements(self.COURSE_TITLE)

    def get_course_images(self):
        return self.find_elements(self.COURSE_IMAGE)

    def open_first_course(self):
        cards = self.find_elements(self.COURSE_CARD)
        self.scroll_to(cards[0])
        self.pause(2)
        self.driver.execute_script("arguments[0].click();", cards[0])

    def search_course(self, keyword):
        box = self.find_element(self.SEARCH_INPUT)
        self.scroll_to(box)
        box.clear()
        box.send_keys(keyword)
        self.find_clickable(self.SEARCH_BTN).click()
        self.pause(2)

    def click_learn_more(self):
        button = self.find_element(self.LEARN_MORE_BTN)
        self.scroll_to(button)
        self.driver.execute_script("arguments[0].click();", button)

    def click_get_admission(self):
        button = self.find_clickable(self.GET_ADMISSION)
        self.scroll_to(button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", button)

    def click_send_enquiry(self):
        button = self.find_clickable(self.SEND_ENQUIRY)
        self.scroll_to(button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", button)

    def has_no_results_message(self):
        return self.is_visible(self.NO_RESULTS_MSG)

    def scroll_to_search_results(self):
        heading = self.find_element(self.RESULT_SECTION)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth', block:'start'});",heading)
        self.pause(2)
