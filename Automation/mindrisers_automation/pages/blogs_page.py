from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class BlogsPage(BasePage):

    PAGE_PATH    = "/blogs"

    BLOG_CARD    = (By.CSS_SELECTOR, "ul.grid > li")
    BLOG_TITLE   = (By.CSS_SELECTOR, "ul.grid > li h2")
    BLOG_IMAGE   = (By.CSS_SELECTOR, "ul.grid > li img")
    BLOG_LINK    = (By.CSS_SELECTOR, "ul.grid li a[href*='/blogs/']")
    PAGINATION   = (By.CSS_SELECTOR, "ul.rc-pagination")
    FOOTER       = (By.TAG_NAME, "footer")

    SEARCH_BOX   = (By.NAME, "searchTerm")
    SEARCH_BUTTON= (By.CSS_SELECTOR, "form button.btn-simple")
    NO_BLOG_FOUND= (By.XPATH, "//div[contains(@class,'text-center')]//p[text()='No Such Blog Found']")
    PAGE_2       = (By.XPATH, "//li[contains(@class,'rc-pagination-item')]//a[text()='2']")
    NEXT_PAGE    = (By.XPATH, "//li[contains(@class,'rc-pagination-next')]")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def get_blog_cards(self):
        return self.find_elements(self.BLOG_CARD)

    def open_first_blog(self):
        link = WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(self.BLOG_LINK))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",link)
        self.pause(2)
        old_url = self.driver.current_url
        self.driver.execute_script("arguments[0].click();",link)
        WebDriverWait(self.driver,15).until(lambda d: d.current_url != old_url)
        
        
    def scroll_to_search(self):
        search = self.find_element(self.SEARCH_BOX)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth',block:'center'});",search)
        self.pause(2)

    def search_blog(self, keyword):
        self.scroll_to_search()
        box = self.find_element(self.SEARCH_BOX)
        box.clear()
        box.send_keys(keyword)
        self.find_clickable(self.SEARCH_BUTTON).click()
        self.pause(3)

    def no_blog_message_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.NO_BLOG_FOUND)
            )
            return True
        except Exception:
            return False

    def scroll_to_pagination(self):
        pagination = self.find_element(self.PAGINATION)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth',block:'center'});",pagination)
        self.pause(2)

    def click_page_2(self):
        self.scroll_to_pagination()
        page2 = self.find_clickable(self.PAGE_2)
        self.driver.execute_script("arguments[0].click();", page2)
        self.pause(3)

    def click_next_page(self):
        self.scroll_to_pagination()
        next_btn = self.find_clickable(self.NEXT_PAGE)
        self.driver.execute_script("arguments[0].click();", next_btn)
        self.pause(3)

    def scroll_to_blogs(self):
        blog = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.BLOG_CARD))
        self.driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",blog)
        self.pause(2)
