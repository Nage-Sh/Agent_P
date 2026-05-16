from playwright.sync_api import sync_playwright

def search_web(query):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        page = browser.new_page()

        page.set_viewport_size({
            "width": 1280,
            "height": 720
        })

        search_url = f"https://duckduckgo.com/?q={query}"

        page.goto(search_url)

        page.wait_for_timeout(5000)

        body_text = page.locator("body").inner_text()

        browser.close()

        return body_text[:3000]