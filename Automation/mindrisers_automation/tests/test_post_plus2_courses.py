from pages.post_plus2_courses_page import PostPlus2CoursesPage


class TestPostPlus2Courses:

    def test_page_opens(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        assert "after" in driver.current_url

    def test_course_cards(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        assert len(page.get_course_cards()) > 0

    def test_course_title(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        titles = page.find_elements(PostPlus2CoursesPage.COURSE_TITLE)
        assert len(titles) > 0
        assert any(title.text.strip() for title in titles)

    def test_course_image(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        images = page.find_elements(PostPlus2CoursesPage.COURSE_IMAGE)
        assert len(images) > 0

    def test_course_duration(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        durations = page.find_elements(PostPlus2CoursesPage.COURSE_DURATION)
        assert len(durations) > 0

    def test_learn_more(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        page.click_learn_more()
        assert "/courses/" in driver.current_url

    def test_send_enquiry_button(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        page.click_learn_more()
        page.pause(2)
        page.click_send_enquiry()
        assert "#quick-enquiry" in driver.current_url

    def test_get_admission_button(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause(2)
        page.scroll_to_courses()
        page.click_learn_more()
        page.pause(2)
        page.click_get_admission()
        assert "online-admission" in driver.current_url

    def test_quick_enquiry_form_displayed(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause()
        page.scroll_to_courses()
        page.click_learn_more()
        page.pause()
        page.click_send_enquiry()
        page.pause(1)
        assert page.is_visible(PostPlus2CoursesPage.ENQUIRY_FORM)

    def test_valid_enquiry_submission(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause()
        page.scroll_to_courses()
        page.click_learn_more()
        page.pause()
        page.click_send_enquiry()
        page.pause()
        page.fill_enquiry_form(
            name="Test User",
            email="testuser@example.com",
            mobile="9800000000",
            subject="Course Enquiry",
            message="I would like to know more about this course."
        )
        page.submit_enquiry()
        page.pause(1)
        message = page.find_element(PostPlus2CoursesPage.SUCCESS_MESSAGE)
        assert "submitted successfully" in message.text

    def test_invalid_email_validation(self, driver):
        page = PostPlus2CoursesPage(driver)
        page.open_page()
        page.pause()
        page.scroll_to_courses()
        page.click_learn_more()
        page.pause()
        page.click_send_enquiry()
        page.pause(1)
        page.fill_enquiry_form(
            name="Test User",
            email="abc",
            mobile="9800000000",
            subject="Test",
            message="Hello"
        )
        page.submit_enquiry()
        page.pause(1)
        assert page.is_visible(PostPlus2CoursesPage.ENQUIRY_FORM) or "#quick-enquiry" in driver.current_url

    
