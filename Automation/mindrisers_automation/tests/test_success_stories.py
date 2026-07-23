from pages.success_stories_page import SuccessStoriesPage


class TestSuccessStories:

    def test_page_opens(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.pause(1)
        assert "success-gallery" in driver.current_url

    def test_success_stories_section(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_section()
        assert page.is_visible(SuccessStoriesPage.SECTION)

    def test_student_cards(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert len(page.get_student_cards()) > 0

    def test_student_images(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.STUDENT_IMAGE)

    def test_student_names(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.STUDENT_NAME)

    def test_internship_role(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.INTERNSHIP_ROLE)

    def test_company_name(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.COMPANY_NAME)

    def test_course_taken(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.COURSE_TAKEN)

    def test_tool_icons(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.TOOL_ICONS)

    def test_college_name(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        assert page.is_visible(SuccessStoriesPage.COLLEGE_NAME)

    def test_filter_section(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_filters()
        assert page.is_visible(SuccessStoriesPage.FILTER_SECTION)
        
    def test_tool_redirect(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_cards()
        page.click_first_tool()
        assert "/courses?tag=" in driver.current_url

    def test_footer(self, driver):
        page = SuccessStoriesPage(driver)
        page.open_page()
        page.scroll_to_footer()
        assert page.is_visible(SuccessStoriesPage.FOOTER)
