# Mindrisers Website Test Automation

Built with: **Selenium WebDriver · Python · Pytest · Page Object Model (POM)**

Target site: `https://mindrisers.com.np`

---

## Project Structure

```
mindrisers_automation/
│
├── conftest.py                     ← Browser setup & teardown (Chrome, Edge)
├── pytest.ini                      ← Pytest settings and HTML report config
├── requirements.txt                ← Python packages needed to run
│
├── pages/                          ← Page Object Model classes
│   ├── base_page.py                ← Shared helpers (find, click, wait, pause …)
│   ├── home_page.py                ← Homepage, nav menu, hero CTA, footer
│   ├── all_courses_page.py         ← All Courses listing, search, course cards
│   ├── post_plus2_courses_page.py  ← Post +2 Courses listing and quick enquiry form
│   ├── placement_partners_page.py  ← Placement partner grid and details
│   ├── success_stories_page.py     ← Success stories grid and filters
│   ├── blogs_page.py                ← Blog listing and pagination
│   ├── contact_us_page.py          ← Contact Us form
│   ├── send_enquiry_page.py        ← Online admission / send enquiry form
│   └── footer_page.py              ← Footer links and social icons
│
├── tests/                          ← All test files (one per module)
│   ├── test_homepage.py
│   ├── test_all_courses.py
│   ├── test_post_plus2_courses.py
│   ├── test_placement_partners.py
│   ├── test_success_stories.py
│   ├── test_blogs.py
│   ├── test_contact_us.py
│   ├── test_send_enquiry.py
│   └── test_footer.py
│
└── reports/
    └── report.html                 ← Auto-generated HTML report after every run
```

---

## Prerequisites

| Requirement | Version |
|---|---|
| Python | 3.8 or above |
| Browsers | Chrome / Edge (latest stable) |
| pip | bundled with Python 3.8+ |

---

## Setup & Installation

### Step 1 — Open the project folder

```bash
cd mindrisers_automation
```

### Step 2 — Install all dependencies

```bash
pip install -r requirements.txt
```

This installs `selenium`, `pytest`, `pytest-html`, and `webdriver-manager`.
`webdriver-manager` **automatically downloads the correct browser driver** — no manual ChromeDriver or EdgeDriver setup needed.

### Step 3 — Ensure the reports folder exists

```bash
mkdir reports
```

*(Already included in the project; only needed if the folder is missing.)*

---

## How to Run Tests

```bash
# Run all tests on all browsers (Chrome + Edge)
pytest

# Run on one browser only
pytest -k chrome
pytest -k edge

# Run a specific test module
pytest tests/test_homepage.py
pytest tests/test_all_courses.py

# Run a single test case
pytest tests/test_homepage.py::TestHomePage::test_homepage_loads_successfully

# Verbose output
pytest -v

# Stop on first failure
pytest -x
```

After any run, open **`reports/report.html`** in your browser to see the full HTML test report.

## Key Design Decisions

- **Page Object Model** — each page has its own class; locators and actions live inside the class, not in tests.
- **Locators taken directly from the manual test case sheet** so the automation matches what was already verified manually.
- **Form tests cover both happy path and validation** — valid submissions, required field checks, and invalid email/mobile checks are written as separate test cases.
