from pages.all_courses_page import AllCoursesPage


class TestAllCourses:

    def test_all_courses_page_opens(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        assert "courses" in driver.current_url

    def test_course_cards_displayed(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        cards = page.get_course_cards()
        page.scroll_to(cards[0])
        page.pause(2)
        assert len(cards) > 0

    def test_course_titles(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        titles = page.get_course_titles()
        page.scroll_to(titles[0])
        page.pause(2)
        assert len(titles) > 0

    def test_course_images(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        images = page.get_course_images()
        page.scroll_to(images[0])
        page.pause(2)
        assert len(images) > 0

    def test_learn_more_button(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.click_learn_more()
        page.pause(2)
        assert driver.current_url != page.BASE_URL + page.PAGE_PATH

    def test_get_admission_button(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.open_first_course()
        page.pause(1)
        page.click_get_admission()
        page.pause(1)
        assert "online-admission" in driver.current_url

    def test_send_enquiry_button(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.open_first_course()
        page.pause(2)
        page.click_send_enquiry()
        page.pause(2)
        assert "#quick-enquiry" in driver.current_url or "courses" in driver.current_url

    def test_search_visibility(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.scroll_to(page.find_element(AllCoursesPage.SEARCH_INPUT))
        page.pause(1)
        assert page.is_visible(AllCoursesPage.SEARCH_INPUT)

    def test_search_with_valid_keyword(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.search_course("Python")
        page.scroll_to_search_results()
        assert len(page.get_course_cards()) > 0

    def test_search_with_invalid_keyword(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.search_course("zzzzinvalidcoursezzzz")
        page.scroll_to_search_results()
        assert page.has_no_results_message()

    def test_no_results_message(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.pause(1)
        page.search_course("nosuchcourse123")
        page.scroll_to_search_results()
        assert page.has_no_results_message()

    def test_course_detail_page_opens(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.open_first_course()
        page.pause(2)
        assert "/courses/" in driver.current_url

    def test_browser_back(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        page.open_first_course()
        page.pause(2)
        driver.back()
        page.pause(2)
        assert "/courses" in driver.current_url

    def test_footer(self, driver):
        page = AllCoursesPage(driver)
        page.open_page()
        footer = page.find_element(AllCoursesPage.FOOTER)
        page.scroll_to(footer)
        assert footer.is_displayed()
