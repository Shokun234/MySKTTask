import asyncio
from playwright.async_api import async_playwright
import os

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        file_path = "file://" + os.path.abspath("index.html")
        await page.goto(file_path)

        await page.evaluate("""() => {
            const state = {
                homeworks: [
                    { id: '1', title: 'HW1', subject: 'Math', dueDate: '2020-01-01', done: true },
                    { id: '2', title: 'HW2', subject: 'Math', dueDate: '2099-01-01', done: false },
                    { id: '3', title: 'HW3', subject: 'Science', dueDate: '2099-01-01', done: true }
                ],
                summaries: [
                    { id: 's1', author: 'Bolt', title: 'Performance Tips', body: 'Avoid join in filters', subject: 'Tech' }
                ],
                events: [],
                activity: []
            };
            localStorage.setItem('mysktask_state_v3', JSON.stringify(state));
            location.reload();
        }""")

        await page.wait_for_selector(".stat")

        pending = await page.locator(".stat:has-text('งานรอส่ง') .stat-num").text_content()
        assert pending == "1"
        print("Dashboard Stats Verified")

        await page.click("button[data-page='summaries']")
        await page.wait_for_selector("#summarySearch")

        # Test search
        await page.fill("#summarySearch", "Bolt performance")
        await asyncio.sleep(1) # Wait for render
        summary_titles = await page.locator(".summary-title").all_text_contents()
        print(f"Summary titles found: {summary_titles}")
        assert "Performance Tips" in summary_titles
        print("Summary Search Verified")

        # Test empty state
        await page.fill("#summarySearch", "NonexistentSearchTerm123")
        await asyncio.sleep(1) # Wait for render

        # Print page content if empty state fails
        content = await page.locator("#page-summaries").inner_html()
        print(f"Summaries HTML: {content}")

        assert "ไม่พบ" in content or "ยังไม่มี" in content or "empty" in content
        print("Empty State Verified")

        print("Verification successful!")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify())
