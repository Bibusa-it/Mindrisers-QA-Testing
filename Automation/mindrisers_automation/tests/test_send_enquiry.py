from selenium.webdriver.support.ui import Select
from pages.send_enquiry_page import SendEnquiryPage


class TestSendEnquiry:

    def test_send_enquiry_page_opens(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        assert "online-admission" in driver.current_url.lower()

    def test_form_displayed(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        page.scroll_to_form()
        assert page.is_visible(SendEnquiryPage.FORM)

    def test_fill_form_fields(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        page.fill_form(
            full_name="Bibusa Shrestha",
            email="bibusa@gmail.com",
            mobile="9812345678",
            college="Xavier International College",
            qualification="Bachelor Completed/Running",
            course="Python Training with AI",
            schedule="Morning",
            queries="Automation Testing"
        )
        assert page.find_element(
            SendEnquiryPage.FULL_NAME_FIELD
        ).get_attribute("value") == "Bibusa Shrestha"

        assert page.find_element(
            SendEnquiryPage.EMAIL_FIELD
        ).get_attribute("value") == "bibusa@gmail.com"

        assert page.find_element(
            SendEnquiryPage.MOBILE_FIELD
        ).get_attribute("value") == "9812345678"

        assert page.find_element(
            SendEnquiryPage.COLLEGE_FIELD
        ).get_attribute("value") == "Xavier International College"

        assert Select(
            page.find_element(SendEnquiryPage.QUALIFICATION_DD)
        ).first_selected_option.text == "Bachelor Completed/Running"

        assert Select(
            page.find_element(SendEnquiryPage.COURSE_DD)
        ).first_selected_option.text == "Python Training with AI"

        assert Select(
            page.find_element(SendEnquiryPage.SCHEDULE_DD)
        ).first_selected_option.text == "Morning"

        assert page.find_element(
            SendEnquiryPage.QUERIES_FIELD
        ).get_attribute("value") == "Automation Testing"

    def test_valid_form_submission(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        page.fill_form(
            full_name="Test User",
            email="test@example.com",
            mobile="9800000000",
            college="ABC College",
            qualification="Bachelor Completed/Running",
            course="Python Training with AI",
            schedule="Morning",
            queries="This is an automation test."
        )
        page.choose_internship(True)
        page.submit()
        page.pause(2)
        assert page.find_element(SendEnquiryPage.FULL_NAME_FIELD).get_attribute("value") == "Test User"

    def test_page_title(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        assert "Admission" in driver.title or "Enquiry" in driver.title

    def test_footer(self, driver):
        page = SendEnquiryPage(driver)
        page.open_page()
        page.scroll_to_footer()
        assert page.is_visible(SendEnquiryPage.FOOTER)