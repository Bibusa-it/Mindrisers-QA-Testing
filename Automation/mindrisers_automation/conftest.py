import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.microsoft import EdgeChromiumDriverManager

@pytest.fixture(params=["edge"])
def driver(request):
    browser = request.param

    if browser == "edge":
        options = EdgeOptions()
        options.add_argument("--window-size=1366,768")
        driver = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options
        )

    driver.implicitly_wait(5)

    driver.get("https://mindrisers.com.np/")

    try:
        driver.execute_script("window.localStorage.clear();")
    except Exception:
        pass

    yield driver
    driver.quit()
