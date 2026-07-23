from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class SuccessStoriesPage(BasePage):

    PAGE_PATH = "/success-gallery"

    SECTION = (By.CSS_SELECTOR, ".section-wrapper-m")
    GRID = (By.TAG_NAME, "ul")
    STUDENT_CARD = (By.CSS_SELECTOR, "li.hover\\:shadow-small")
    STUDENT_IMAGE = (By.CSS_SELECTOR, "li.hover\\:shadow-small img")
    STUDENT_NAME = (By.CSS_SELECTOR, "li.hover\\:shadow-small p.font-semibold")
    INTERNSHIP_ROLE = (By.CSS_SELECTOR, "li.hover\\:shadow-small h2")
    COMPANY_NAME = (By.CSS_SELECTOR, "li.hover\\:shadow-small p.font-medium")
    COURSE_TAKEN = (By.XPATH, "//p[contains(text(),'Training')]")
    TOOL_ICONS = (By.CSS_SELECTOR, "li.hover\\:shadow-small ul li a")
    COLLEGE_NAME = (By.XPATH, "//p[@title]")
    FILTER_SECTION = (By.CSS_SELECTOR, ".section-wrapper-p-sm")
    FILTER_BUTTONS = (By.CSS_SELECTOR, ".section-wrapper-p-sm > ul > li")
    FOOTER = (By.TAG_NAME, "footer")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def get_student_cards(self):
        return self.find_elements(self.STUDENT_CARD)

    def get_filter_buttons(self):
        return self.find_elements(self.FILTER_BUTTONS)

    def click_filter(self, name):
        buttons = self.get_filter_buttons()
        for btn in buttons:
            if name.lower() in btn.text.lower():
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", btn
                )
                self.pause(1)
                WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(btn)
                )
                self.driver.execute_script("arguments[0].click();", btn)
                self.pause(2)
                return
        raise Exception(f"{name} filter not found")

    def click_first_tool(self):
        tool = self.find_elements(self.TOOL_ICONS)[0]
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", tool)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", tool)
        self.pause(2)

    def scroll_to_section(self):
        section = self.find_element(self.SECTION)
        self.scroll_to(section)
        self.pause(2)

    def scroll_to_filters(self):
        filters = self.find_element(self.FILTER_SECTION)
        self.scroll_to(filters)
        self.pause(2)

    def scroll_to_footer(self):
        footer = self.find_element(self.FOOTER)
        self.scroll_to(footer)
        self.pause(2)

    def scroll_to_cards(self):
        cards = self.find_elements(self.STUDENT_CARD)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth',block:'center'});",cards[0])
        self.pause(2)
