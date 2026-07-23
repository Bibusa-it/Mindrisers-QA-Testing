from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class HomePage(BasePage):

    LOGO = (By.CSS_SELECTOR, 'a[href="/"] img[alt="Mindrisers Institute logo"]')
    BROWSE_MENU = (By.XPATH, "//button[@aria-haspopup='true' and contains(.,'Browse')]")
    ALL_COURSES_MENU = (By.CSS_SELECTOR, 'a[href="/courses"]')
    POST_PLUS2_MENU = (By.CSS_SELECTOR, 'a[href="/after+2-courses"]')
    PLACEMENT_MENU = (By.CSS_SELECTOR, 'a[href="/placement-partner"]')
    SUCCESS_MENU = (By.CSS_SELECTOR, 'a[href="/success-gallery"]')
    BLOGS_MENU = (By.CSS_SELECTOR, 'a[href="/blogs"]')
    CONTACT_MENU = (By.CSS_SELECTOR, 'a[href="/contact-us"]')
    SECURE_YOUR_FUTURE_BTN = (By.CSS_SELECTOR, 'a[href="/online-admission"].group')
    SEND_ENQUIRY_BTN = (By.CSS_SELECTOR, 'a[href="/online-admission"]')
    FOOTER = (By.TAG_NAME, "footer")

    CATEGORY_SECTION = (By.XPATH, "//div[@class='container flex items-center justify-center gap-x-4 py-3']")
    CATEGORY_MENU = (By.CSS_SELECTOR, "div.absolute")
    CATEGORY_ITEMS = (By.CSS_SELECTOR, "div.absolute a")
    DATA_SCIENCE = (By.XPATH, "//button[contains(.,'Data Science')]")
    WEB_DEVELOPMENT = (By.XPATH, "//button[contains(.,'Web Development')]")
    DESIGN_MULTIMEDIA = (By.XPATH, "//button[contains(.,'Design & Multimedia')]")
    SECURITY = (By.XPATH, "//button[contains(.,'Security')]")
    MARKETING = (By.XPATH, "//button[contains(.,'Marketing')]")

    ABOUT_US = (By.XPATH, "//span[contains(text(),'About Us')]")

    PLACEMENT_SECTION = (By.XPATH, "//h2[contains(@class,'header-lg') and contains(.,'Placement')]")
    VIEW_MORE_PLACEMENT = (By.XPATH, "//a[contains(text(),'View More Placement Partners')]")

    SUCCESS_SECTION = (By.XPATH, "//h2[contains(.,'Success Stories That Inspire')]")
    VIEW_MORE_SUCCESS = (By.XPATH, "//a[@href='/success-gallery']")

    POPULAR_COURSES = (By.XPATH, "//h2[contains(.,'Popular Courses')]")
    EXPLORE_MORE = (By.XPATH, "//a[contains(text(),'Explore More Courses')]")

    CALLBACK_FORM = (By.XPATH, "//select[@id='course']/ancestor::form")
    CALLBACK_COURSE = (By.ID, "course")
    CALLBACK_NAME = (By.XPATH, "//input[@name='name']")
    CALLBACK_EMAIL = (By.XPATH, "//input[@name='email']")
    CALLBACK_PHONE = (By.XPATH, "//input[@name='mobile_no']")
    CALLBACK_SUBMIT = (By.XPATH,"//select[@id='course']/ancestor::form//button[@type='submit']")

    TESTIMONIAL_SECTION = (By.XPATH,"//h2[contains(.,'Trusted by Our')]")
    TESTIMONIAL_CARDS = (By.XPATH,"//h2[contains(.,'Trusted by Our')]/ancestor::section//div[contains(@class,'swiper-slide')]")
    
    def click_logo(self):
        self.find_clickable(self.LOGO).click()
        
    def click_browse(self):
        self.find_clickable(self.BROWSE_MENU).click()

    def click_all_courses(self):
        self.click_browse()
        self.find_clickable(self.ALL_COURSES_MENU).click()

    def click_post_plus2_courses(self):
        self.click_browse()
        self.find_clickable(self.POST_PLUS2_MENU).click()

    def click_placement_partners(self):
        self.click_browse()
        self.find_clickable(self.PLACEMENT_MENU).click()

    def click_success_stories(self):
        self.click_browse()
        self.find_clickable(self.SUCCESS_MENU).click()

    def click_blogs(self):
        self.click_browse()
        self.find_clickable(self.BLOGS_MENU).click()

    def click_contact_us(self):
        element = self.find_clickable(self.CONTACT_MENU)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();",element)
        
    def click_secure_your_future_button(self):
        element = self.find_clickable(self.SECURE_YOUR_FUTURE_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", element)

    def click_send_enquiry(self):
        buttons = self.find_elements(self.SEND_ENQUIRY_BTN)
        button = buttons[-1]
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", button)

    def get_footer(self):
        return self.find_element(self.FOOTER)

    def click_category_dropdown(self):
        self.find_clickable(self.CATEGORY_DROPDOWN).click()

    def click_data_science(self):
        self.find_clickable(self.DATA_SCIENCE).click()

    def click_web_development(self):
        self.find_clickable(self.WEB_DEVELOPMENT).click()

    def click_design_multimedia(self):
        self.find_clickable(self.DESIGN_MULTIMEDIA).click()

    def click_security(self):
        self.find_clickable(self.SECURITY).click()

    def click_marketing(self):
        self.find_clickable(self.MARKETING).click()
        
    def get_category_courses(self):
        return self.find_elements(self.CATEGORY_ITEMS)

    def click_view_more_placement(self):
        button = self.find_clickable(self.VIEW_MORE_PLACEMENT)
        self.scroll_to(button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();", button)

    def click_view_more_success(self):
        button = self.find_element(self.VIEW_MORE_SUCCESS)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();",button)

    def click_explore_more(self):
        button = self.find_element(self.EXPLORE_MORE)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",button)
        self.pause(1)
        self.driver.execute_script("arguments[0].click();",button)

    def submit_callback(self, name, email, phone):
        form = self.find_element(self.CALLBACK_FORM)
        self.scroll_to(form)
        course = Select(self.find_element(self.CALLBACK_COURSE))
        course.select_by_value("9")
        name_box = self.find_element(self.CALLBACK_NAME)
        name_box.clear()
        name_box.send_keys(name)
        email_box = self.find_element(self.CALLBACK_EMAIL)
        email_box.clear()
        email_box.send_keys(email)
        phone_box = self.find_element(self.CALLBACK_PHONE)
        phone_box.clear()
        phone_box.send_keys(phone)
        button = self.find_clickable(self.CALLBACK_SUBMIT)
        self.scroll_to(button)
        self.pause(1)
        button.click()