import asyncio
from playwright.async_api import async_playwright
import os
import subprocess
import time

async def main():
    # Start a local server
    server = subprocess.Popen(['python3', '-m', 'http.server', '8000'])
    time.sleep(2)  # Give it time to start

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Navigate to the app
        await page.goto('http://localhost:8000')

        # Inject an XSS payload into localStorage via a summary
        payload = {
            'id': 'xss-summary',
            'author': 'Hacker',
            'subject': 'General',
            'title': 'XSS Test',
            'body': 'Click the link!',
            'link': 'javascript:window.xss_vulnerable=true',
            'comments': [],
            'createdAt': '2023-01-01T00:00:00.000Z'
        }

        await page.evaluate(f"""
            const state = JSON.parse(localStorage.getItem('mysktask_state_v3') || '{{}}');
            state.summaries = [ {payload} ];
            localStorage.setItem('mysktask_state_v3', JSON.stringify(state));
        """)

        await page.reload()

        # Click the link
        await page.click('button[data-page="summaries"]')
        await page.click('a:has-text("เปิดลิงก์แนบ")')

        # Check if XSS executed
        vulnerable = await page.evaluate("window.xss_vulnerable")
        print(f"XSS Vulnerable: {vulnerable}")

        await browser.close()

    server.terminate()

if __name__ == "__main__":
    asyncio.run(main())
