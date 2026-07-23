from pages.blogs_page import BlogsPage


class TestBlogs:

    def test_blog_page_opens(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        assert "blogs" in driver.current_url

    def test_blog_cards(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        assert len(page.get_blog_cards()) > 0

    def test_blog_title(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        assert page.is_visible(BlogsPage.BLOG_TITLE)

    def test_blog_image(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        assert page.is_visible(BlogsPage.BLOG_IMAGE)

    def test_blog_details_page(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        page.open_first_blog()
        page.pause(1)
        assert "/blogs/" in driver.current_url
        
    def test_browser_back(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.scroll_to_blogs()
        page.open_first_blog()
        page.pause(1)
        driver.back()
        page.wait.until(lambda d: "/blogs" in d.current_url)
        assert "/blogs" in driver.current_url
        

    def test_footer(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        footer = page.find_element(BlogsPage.FOOTER)
        page.driver.execute_script(
            "arguments[0].scrollIntoView({behavior:'smooth',block:'center'});",
            footer
        )
        page.pause(2)
        assert page.is_visible(BlogsPage.FOOTER)

    def test_search_box(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        assert page.is_visible(BlogsPage.SEARCH_BOX)

    def test_search_valid_blog(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.search_blog("Which Platform Should Nepali Creators Start On in 2026?")
        assert len(page.get_blog_cards()) > 0

    def test_search_invalid_blog(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.search_blog("abcdefgh12345")
        assert page.no_blog_message_displayed()

    def test_pagination(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.click_page_2()
        assert page.is_visible(BlogsPage.PAGINATION)

    def test_next_page(self, driver):
        page = BlogsPage(driver)
        page.open_page()
        page.click_next_page()
        assert page.is_visible(BlogsPage.PAGINATION)
