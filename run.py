# run.py

from scraper import fetch_jobs
from processor import process_jobs
from storage import init_db, save_jobs
from reporter import generate_report


def main():
    print("\n--- RUN START ---\n")

    init_db()

    jobs = fetch_jobs()
    processed = process_jobs(jobs)
    save_jobs(processed)

    generate_report()

    print("\n--- RUN END ---\n")


if __name__ == "__main__":
    main()
