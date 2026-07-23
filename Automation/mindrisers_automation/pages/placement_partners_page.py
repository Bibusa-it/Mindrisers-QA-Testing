from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PlacementPartnersPage(BasePage):

    PAGE_PATH      = "/placement-partner"

    PARTNER_GRID   = (By.CSS_SELECTOR, "ul.grid")
    PARTNER_CARD   = (By.CSS_SELECTOR, "ul.grid > li")
    PARTNER_LINK   = (By.CSS_SELECTOR, "ul.grid > li > a")
    PARTNER_LOGO   = (By.CSS_SELECTOR, "ul.grid > li > a > div > img")
    COMPANY_NAME   = (By.CSS_SELECTOR, "ul.grid > li h3")
    INDUSTRY       = (By.CSS_SELECTOR, "ul.grid > li p:nth-of-type(1)")
    LOCATION       = (By.CSS_SELECTOR, "ul.grid > li p:nth-of-type(2)")
    WEBSITE        = (By.CSS_SELECTOR, "ul.grid > li p:nth-of-type(3) span")
    FOOTER         = (By.TAG_NAME, "footer")

    def open_page(self):
        self.go_to(self.PAGE_PATH)

    def get_partner_cards(self):
        return self.find_elements(self.PARTNER_CARD)

    def get_company_names(self):
        return self.find_elements(self.COMPANY_NAME)

    def get_partner_logos(self):
        return self.find_elements(self.PARTNER_LOGO)

    def get_websites(self):
        return self.find_elements(self.WEBSITE)

    def click_company(self, company_name):
        cards = self.find_elements(self.PARTNER_CARD)
        for card in cards:
            name = card.find_element(*self.COMPANY_NAME).text
            if company_name.lower() == name.lower():
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",card)
                self.pause(2)
                link = card.find_element(By.TAG_NAME, "a")
                old_window = self.driver.current_window_handle
                self.driver.execute_script("arguments[0].click();",link)
                self.pause(3)
                if len(self.driver.window_handles) > 1:
                    self.driver.switch_to.window(self.driver.window_handles[-1])
                return old_window
        raise Exception(f"{company_name} not found")

    def scroll_to_partner_grid(self):
        grid = self.find_element(self.PARTNER_GRID)
        self.driver.execute_script("""arguments[0].scrollIntoView({behavior:'smooth',block:'center'});""", grid)
        self.pause(2)
