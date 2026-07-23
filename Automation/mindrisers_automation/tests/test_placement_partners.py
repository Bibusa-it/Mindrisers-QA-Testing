from pages.placement_partners_page import PlacementPartnersPage


class TestPlacementPartners:

    def test_page_opens(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        page.scroll_to_partner_grid()
        assert "placement-partner" in driver.current_url

    def test_partner_grid(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        page.scroll_to_partner_grid()
        assert page.is_visible(PlacementPartnersPage.PARTNER_GRID)

    def test_partner_cards(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        page.scroll_to_partner_grid()
        assert len(page.get_partner_cards()) > 0

    def test_partner_information(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        page.scroll_to_partner_grid()

        assert len(page.get_partner_cards()) > 0
        assert len(page.get_company_names()) > 0
        assert len(page.get_partner_logos()) > 0
        assert len(page.get_websites()) > 0

        assert page.is_visible(PlacementPartnersPage.INDUSTRY)
        assert page.is_visible(PlacementPartnersPage.LOCATION)

        for logo in page.get_partner_logos()[:5]:
            width = driver.execute_script(
                "return arguments[0].naturalWidth",
                logo
            )
            assert width > 0

    def test_company_logo_redirect(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        page.scroll_to_partner_grid()
        old_window = page.click_company("ODCuR")
        assert "odcru.com" in driver.current_url.lower()

        if len(driver.window_handles) > 1:
            driver.close()
            driver.switch_to.window(old_window)

    def test_footer(self, driver):
        page = PlacementPartnersPage(driver)
        page.open_page()
        footer = page.find_element(PlacementPartnersPage.FOOTER)
        page.scroll_to(footer)
        assert page.is_visible(PlacementPartnersPage.FOOTER)
