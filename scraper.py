# scraper.py

import requests
from storage import init_db, save_jobs

URL = "https://remotive.com/api/remote-jobs?search=python"

def fetch_jobs():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        res = requests.get(URL, headers=headers, timeout=10)
        print("Status:", res.status_code)
    except Exception as e:
        print("Connection error:", e)
        return []

    if res.status_code != 200:
        print("Bad response")
        return []

    try:
        data = res.json()
    except Exception as e:
        print("JSON error:", e)
        return []

    jobs = []

    for job in data.get("jobs", []):
        jobs.append({
            "title": job.get("title"),
            "company": job.get("company_name")
        })

    print("Jobs fetched:", len(jobs))
    return jobs


if __name__ == "__main__":
    init_db()
    data = fetch_jobs()
    save_jobs(data)
