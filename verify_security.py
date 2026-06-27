import asyncio
from playwright.async_api import async_playwright
import subprocess
import time
import os

async def main():
    server = subprocess.Popen(['python3', '-m', 'http.server', '8000'])
    time.sleep(2)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://localhost:8000')

        print("--- Testing XSS protection ---")
        payload = {
            'id': 'xss-summary',
            'author': 'Hacker',
            'subject': 'General',
            'title': 'XSS Test',
            'body': 'Click the link!',
            'link': 'javascript:window.xss_executed=true',
            'comments': [],
            'createdAt': '2023-01-01T00:00:00.000Z'
        }
        await page.evaluate(f"""
            const state = JSON.parse(localStorage.getItem('mysktask_state_v3') || '{{}}');
            state.summaries = [ {payload} ];
            localStorage.setItem('mysktask_state_v3', JSON.stringify(state));
        """)
        await page.reload()
        await page.click('button[data-page="summaries"]')

        href = await page.get_attribute('article.summary a:has-text("เปิดลิงก์แนบ")', 'href')
        print(f"Summary link href: {href}")

        await page.click('article.summary a:has-text("เปิดลิงก์แนบ")')
        xss_executed = await page.evaluate("window.xss_executed")
        print(f"XSS Executed: {xss_executed}")

        print("\n--- Testing Admin Guard ---")
        # Try to delete homework via console while not in admin mode
        # First add a dummy homework
        await page.evaluate("""
            const state = JSON.parse(localStorage.getItem('mysktask_state_v3') || '{}');
            state.homeworks = [{ id: 'test-hw', title: 'Test', subject: 'Math', dueDate: '2025-12-31', done: false }];
            localStorage.setItem('mysktask_state_v3', JSON.stringify(state));
        """)
        await page.reload()
        await page.click('button[data-page="homework"]')

        # Use selector that includes parent to avoid ambiguity
        hw_locator = page.locator('#page-homework article[data-id="test-hw"]')
        hw_exists = await hw_locator.is_visible()
        print(f"Homework exists before unauthorized delete: {hw_exists}")

        # Call deleteHomework from console
        await page.evaluate("deleteHomework('test-hw')")

        # Check if it still exists
        hw_exists_after = await hw_locator.is_visible()
        print(f"Homework exists after unauthorized delete: {hw_exists_after}")

        print("\n--- Verifying app still works (Dashboard) ---")
        await page.click('button[data-page="dashboard"]')
        title = await page.text_content('#pageTitle')
        print(f"Dashboard title: {title}")

        await browser.close()

    server.terminate()

if __name__ == "__main__":
    asyncio.run(main())
