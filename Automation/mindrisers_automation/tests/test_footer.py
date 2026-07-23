from pages.footer_page import FooterPage


class TestFooter:

    def test_footer_displayed(self, driver):
        page = FooterPage(driver)
        page.open()
        page.pause(2)
        page.scroll_to_footer()
        assert page.is_visible(FooterPage.FOOTER)

    def test_our_courses_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.OUR_COURSES)
        page.pause(2)
        assert "/courses" in driver.current_url

    def test_post_plus2_courses_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.POST_PLUS2_COURSES)
        page.pause(1)
        assert "/after+2-courses" in driver.current_url

    def test_placement_partner_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.PLACEMENT_PARTNER)
        page.pause(1)
        assert "/placement-partner" in driver.current_url

    def test_success_stories_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.SUCCESS_STORIES)
        page.pause(1)
        assert "/success-gallery" in driver.current_url

    def test_blogs_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.BLOGS)
        page.pause(1)
        assert "/blogs" in driver.current_url

    def test_request_certificate_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.REQUEST_CERTIFICATE)
        page.pause(1)
        assert "/certificate/request-new" in driver.current_url

    def test_validate_certificate_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_link(FooterPage.VALIDATE_CERTIFICATE)
        assert "/certificate/request-new" in driver.current_url

    def test_facebook_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_social_link(FooterPage.FACEBOOK)
        assert "facebook.com" in driver.current_url

    def test_instagram_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_social_link(FooterPage.INSTAGRAM)
        assert "instagram.com" in driver.current_url

    def test_linkedin_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_social_link(FooterPage.LINKEDIN)
        assert "linkedin.com" in driver.current_url

    def test_x_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_social_link(FooterPage.TWITTER_X)
        assert ("x.com" in driver.current_url or "twitter.com" in driver.current_url)

    def test_viber_redirect(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        page.click_social_link(FooterPage.VIBER)
        assert "viber" in driver.current_url.lower()

    def test_terms_displayed(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        assert page.is_visible(FooterPage.TERMS_CONDITIONS)

    def test_cookies_displayed(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        assert page.is_visible(FooterPage.COOKIES)

    def test_privacy_displayed(self, driver):
        page = FooterPage(driver)
        page.open()
        page.scroll_to_footer()
        assert page.is_visible(FooterPage.PRIVACY_POLICY)
