from scraper import scrape_jobs
from exporter import save_to_excel


def main():

    print("🚀 Starting LinkedIn Job Agent...")

    jobs = scrape_jobs()

    save_to_excel(jobs)

    print("✅ Done!")


if __name__ == "__main__":
    main()