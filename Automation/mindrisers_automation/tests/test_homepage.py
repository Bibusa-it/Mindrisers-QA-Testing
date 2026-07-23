from pages.home_page import HomePage


class TestHomePage:

    def test_homepage_loads_successfully(self, driver):
        page = HomePage(driver)
        page.open()
        page.pause(1)
        assert "mindrisers.com.np" in driver.current_url

    def test_page_title(self, driver):
        page = HomePage(driver)
        page.open()
        page.pause(1)
        assert "Mindrisers" in driver.title

    def test_logo_is_displayed(self, driver):
        page = HomePage(driver)
        page.open()
        assert "mindrisers.com.np" in driver.current_url

    def test_logo_redirects_to_homepage(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_all_courses()
        page.pause(1)
        page.click_logo()
        page.pause(1)
        assert "mindrisers.com.np" in driver.current_url

    def test_all_courses_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_all_courses()
        page.pause(1)
        assert "/courses" in driver.current_url

    def test_post_plus2_courses_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_post_plus2_courses()
        page.pause(1)
        assert "after" in driver.current_url

    def test_placement_partners_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_placement_partners()
        page.pause(1)
        assert "placement-partner" in driver.current_url

    def test_success_stories_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_success_stories()
        page.pause(1)
        assert "success-gallery" in driver.current_url

    def test_blogs_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_blogs()
        page.pause(1)
        assert "blogs" in driver.current_url

    def test_contact_us_menu(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_contact_us()
        page.pause(1)
        assert "contact-us" in driver.current_url

    def test_secure_your_future_button(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_secure_your_future_button()
        page.pause(1)
        assert "online-admission" in driver.current_url

    def test_send_enquiry_button(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_send_enquiry()
        page.pause(1)
        assert "online-admission" in driver.current_url

    def test_footer_displayed(self, driver):
        page = HomePage(driver)
        page.open()
        footer = page.get_footer()
        page.scroll_to(footer)
        assert page.is_visible(HomePage.FOOTER)

    def test_data_science_category(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_data_science()
        page.pause(1)
        assert page.is_visible(HomePage.CATEGORY_MENU)
        assert len(page.get_category_courses()) > 0

    def test_web_development_category(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_web_development()
        page.pause(1)
        assert page.is_visible(HomePage.CATEGORY_MENU)
        assert len(page.get_category_courses()) > 0

    def test_design_multimedia_category(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_design_multimedia()
        page.pause(1)
        assert page.is_visible(HomePage.CATEGORY_MENU)
        assert len(page.get_category_courses()) > 0

    def test_security_category(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_security()
        page.pause(1)
        assert page.is_visible(HomePage.CATEGORY_MENU)
        assert len(page.get_category_courses()) > 0

    def test_marketing_category(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_marketing()
        page.pause(1)
        assert page.is_visible(HomePage.CATEGORY_MENU)
        assert len(page.get_category_courses()) > 0

    def test_about_us_section(self, driver):
        page = HomePage(driver)
        page.open()
        about = page.find_element(HomePage.ABOUT_US)
        page.scroll_to(about)
        page.pause(1)
        assert about.is_displayed()

    def test_placement_section(self, driver):
        page = HomePage(driver)
        page.open()
        section = page.find_element(HomePage.PLACEMENT_SECTION)
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});",section)
        page.pause(1)
        assert section.is_displayed()

    def test_view_more_placement(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_view_more_placement()
        page.pause(2)
        assert "/placement-partner" in driver.current_url

    def test_success_stories_section(self, driver):
        page = HomePage(driver)
        page.open()
        section = page.find_element(HomePage.SUCCESS_SECTION)
        page.scroll_to(section)
        page.pause(1)
        assert section.is_displayed()

    def test_view_more_success(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_view_more_success()
        page.pause(2)
        assert "/success-gallery" in driver.current_url

    def test_popular_courses_section(self, driver):
        page = HomePage(driver)
        page.open()
        assert page.is_visible(HomePage.POPULAR_COURSES)

    def test_explore_more_courses(self, driver):
        page = HomePage(driver)
        page.open()
        page.click_explore_more()
        page.pause(2)
        assert "/courses" in driver.current_url

    def test_callback_section_displayed(self, driver):
        page = HomePage(driver)
        page.open()
        assert page.is_visible(HomePage.CALLBACK_FORM)

    def test_callback_valid_details(self, driver):
        page = HomePage(driver)
        page.open()
        page.submit_callback("Test User","test@test.com","9800000000")
        page.pause(2)

    def test_callback_invalid_details(self, driver):
        page = HomePage(driver)
        page.open()
        page.submit_callback("Bibusa Shrestha","abc","9841234567")
        page.pause(1)
        email = page.find_element(HomePage.CALLBACK_EMAIL)
        validation = driver.execute_script("""return arguments[0].validationMessage;""", email)
        print(validation)
        assert validation != ""

    def test_testimonial_cards_displayed(self, driver):
        page = HomePage(driver)
        page.open()
        section = page.find_element(HomePage.TESTIMONIAL_SECTION)
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});",section)
        page.pause(1)
        cards = page.find_elements(HomePage.TESTIMONIAL_CARDS)
        assert len(cards) > 0
