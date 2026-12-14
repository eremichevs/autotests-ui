import pytest
from playwright.sync_api import Page, expect


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list(chromium_page_with_state: Page) -> None:
    chromium_page_with_state.goto(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses", wait_until="networkidle"
    )

    page_title = chromium_page_with_state.get_by_test_id("courses-list-toolbar-title-text")
    expect(page_title).to_be_visible()
    expect(page_title).to_have_text("Courses")

    result_title = chromium_page_with_state.get_by_test_id("courses-list-empty-view-title-text")
    expect(result_title).to_be_visible()
    expect(result_title).to_have_text("There is no results")

    courses_icon = chromium_page_with_state.get_by_test_id("courses-list-empty-view-icon")
    expect(courses_icon).to_be_visible()

    page_text = chromium_page_with_state.get_by_test_id("courses-list-empty-view-description-text")
    expect(page_text).to_be_visible()
    expect(page_text).to_have_text("Results from the load test pipeline will be displayed here")
