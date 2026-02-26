

# ## with no pagenation 


# from playwright.sync_api import sync_playwright
# from config import SEARCH_URL

# # ✅ LinkedIn base URL
# BASE_URL = "https://www.linkedin.com"


# def scrape_jobs():

#     jobs = []

#     with sync_playwright() as p:

#         # -------------------------------
#         # Launch Browser
#         # -------------------------------
#         browser = p.chromium.launch(
#             headless=False,
#             slow_mo=50
#         )

#         page = browser.new_page()

#         # -------------------------------
#         # STEP 1 — LOGIN
#         # -------------------------------
#         page.goto("https://www.linkedin.com/login")

#         print("✅ Please login manually in the opened browser...")

#         page.wait_for_function(
#             """() => {
#                 return window.location.href.includes("linkedin.com") &&
#                        !window.location.href.includes("login") &&
#                        !window.location.href.includes("checkpoint");
#             }""",
#             timeout=180000
#         )

#         print("✅ Login successful!")

#         # -------------------------------
#         # STEP 2 — OPEN JOB SEARCH PAGE
#         # -------------------------------
#         page.goto(SEARCH_URL)

#         print("⏳ Waiting for jobs to load...")

#         page.wait_for_selector(
#             'a[href*="/jobs/view/"]',
#             timeout=60000
#         )

#         print("✅ Jobs loaded")

#         # -------------------------------
#         # STEP 3 — SCROLL PAGE
#         # -------------------------------
#         print("🔄 Scrolling page to load more jobs...")

#         for _ in range(12):
#             page.mouse.wheel(0, 6000)
#             page.wait_for_timeout(2000)

#         # -------------------------------
#         # STEP 4 — EXTRACT JOB LINKS
#         # -------------------------------
#         print("📄 Extracting jobs...")

#         job_links = page.query_selector_all(
#             'a[href*="/jobs/view/"]'
#         )

#         seen_links = set()

#         for link in job_links:
#             try:
#                 href = link.get_attribute("href")

#                 if not href:
#                     continue

#                 # ✅ Convert relative URL → absolute URL
#                 if href.startswith("/"):
#                     href = BASE_URL + href

#                 # remove tracking parameters
#                 href = href.split("?")[0]

#                 if href in seen_links:
#                     continue

#                 seen_links.add(href)

#                 # Extract title
#                 title_el = link.query_selector("span[aria-hidden='true']")
#                 title = title_el.inner_text().strip() if title_el else "AI Job"

#                 jobs.append({
#                     "Title": title,
#                     "Company": "N/A",
#                     "Link": href
#                 })

#             except Exception:
#                 continue

#         browser.close()

#     print(f"✅ Total jobs scraped: {len(jobs)}")

#     return jobs


from playwright.sync_api import sync_playwright
from config import SEARCH_URL

BASE_URL = "https://www.linkedin.com"


def scrape_jobs():

    jobs = []

    with sync_playwright() as p:

        # -------------------------------
        # Launch Browser
        # -------------------------------
        browser = p.chromium.launch(
            headless=False,
            slow_mo=50
        )

        page = browser.new_page()

        # -------------------------------
        # STEP 1 — LOGIN
        # -------------------------------
        page.goto("https://www.linkedin.com/login")

        print("✅ Please login manually in the opened browser...")

        page.wait_for_function(
            """() => {
                return window.location.href.includes("linkedin.com") &&
                       !window.location.href.includes("login") &&
                       !window.location.href.includes("checkpoint");
            }""",
            timeout=180000
        )

        print("✅ Login successful!")

        # -------------------------------
        # STEP 2 — PAGINATION LOOP
        # -------------------------------
        print("🚀 Starting pagination scraping...")

        seen_links = set()

        # Each page has ~25 jobs
        for start in range(0, 100, 25):   # 0,25,50,75

            paginated_url = f"{SEARCH_URL}&start={start}"
            print(f"\n📄 Opening page offset: {start}")

            page.goto(paginated_url)

            try:
                page.wait_for_selector(
                    'a[href*="/jobs/view/"]',
                    timeout=60000
                )
            except:
                print("⚠️ No jobs found on this page.")
                continue

            page.wait_for_timeout(4000)

            job_links = page.query_selector_all(
                'a[href*="/jobs/view/"]'
            )

            print(f"🔎 Found {len(job_links)} raw links")

            for link in job_links:
                try:
                    href = link.get_attribute("href")

                    if not href:
                        continue

                    # Convert relative → absolute
                    if href.startswith("/"):
                        href = BASE_URL + href

                    # Remove tracking parameters
                    href = href.split("?")[0]

                    if href in seen_links:
                        continue

                    seen_links.add(href)

                    # Extract title
                    title_el = link.query_selector(
                        "span[aria-hidden='true']"
                    )
                    title = (
                        title_el.inner_text().strip()
                        if title_el else "AI Job"
                    )

                    jobs.append({
                        "Title": title,
                        "Company": "N/A",
                        "Link": href
                    })

                except Exception:
                    continue

        browser.close()

    print(f"\n✅ Total jobs scraped: {len(jobs)}")

    return jobs
