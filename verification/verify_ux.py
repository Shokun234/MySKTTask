import os
from playwright.sync_api import sync_playwright

def run_cuj(page):
    # Use absolute path for file:// URL
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)

    # 1. Verify Dashboard empty state CTA
    print("Checking Dashboard empty state CTA...")
    # The button is inside the dashboard card list
    sync_btn = page.get_by_role("button", name="ซิงค์ตอนนี้")
    if sync_btn.is_visible():
        print("Sync Now button is visible in Dashboard empty state.")
    else:
        print("Sync Now button NOT found in Dashboard.")

    sync_btn.click()
    page.wait_for_timeout(1000)

    # 2. Verify redirect to Admin page
    if page.locator("#page-admin").is_visible():
        print("Correctly redirected to Admin page after clicking Sync without Sheet ID.")
    else:
        print(f"Failed to redirect to Admin page. Active page classes: {page.locator('.page.active').get_attribute('id')}")

    page.screenshot(path="verification/screenshots/admin_redirect.png")
    page.wait_for_timeout(500)

    # 3. Verify Homework Filters and Reset
    print("Checking Homework filters...")
    # Use the nav button
    page.locator(".nav-item").filter(has_text="การบ้าน").click()
    page.wait_for_timeout(500)

    # Fill search
    page.locator("#hwSearch").fill("nonexistent task 123")
    page.wait_for_timeout(1000)

    clear_btn = page.get_by_role("button", name="✕ ล้างการค้นหาและฟิลเตอร์")
    if clear_btn.is_visible():
        print("Clear filters button is visible.")
    else:
        print("Clear filters button NOT found.")

    page.screenshot(path="verification/screenshots/homework_search.png")

    # Click reset from empty state
    page.get_by_role("button", name="ล้างฟิลเตอร์").click()
    page.wait_for_timeout(1000)

    search_val = page.locator("#hwSearch").input_value()
    if search_val == "":
        print("Search cleared successfully.")
    else:
        print(f"Search NOT cleared. Value: '{search_val}'")

    # 4. Check Accessibility labels (Calendar)
    print("Checking Calendar accessibility labels...")
    page.locator(".nav-item").filter(has_text="ปฏิทิน").click()
    page.wait_for_timeout(500)

    cal_day = page.locator(".cal-day").first
    label = cal_day.get_attribute("aria-label")
    print(f"Sample Calendar Aria-Label: {label}")

    page.screenshot(path="verification/screenshots/final_state.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
