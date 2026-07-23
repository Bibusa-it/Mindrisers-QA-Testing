from pages.contact_us_page import ContactUsPage


class TestContactUs:

    def test_contact_page_opens(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        assert "contact-us" in driver.current_url

    def test_contact_form_displayed(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        page.smooth_scroll_to(ContactUsPage.NAME_FIELD)
        assert page.contact_form_displayed()

    def test_required_validation(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        page.smooth_scroll_to(ContactUsPage.NAME_FIELD)
        page.submit()
        assert page.is_present(ContactUsPage.NAME_FIELD)

    def test_address_displayed(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        page.smooth_scroll_to(ContactUsPage.ADDRESS)
        assert page.contact_information_displayed()

    def test_google_map_displayed(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        page.smooth_scroll_to(ContactUsPage.MAP)
        assert page.google_map_displayed()

    def test_social_media_links(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        old = page.click_social_link(ContactUsPage.FACEBOOK)
        assert "facebook.com" in driver.current_url.lower()
        driver.close()
        driver.switch_to.window(old)

    def test_footer(self, driver):
        page = ContactUsPage(driver)
        page.open_page()
        page.smooth_scroll_to(ContactUsPage.FOOTER)
        assert page.is_visible(ContactUsPage.FOOTER)
