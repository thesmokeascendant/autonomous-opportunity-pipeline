# processor.py

KEYWORDS = {
    # core signals
    "python": 5,
    "backend": 4,
    "api": 3,
    "automation": 4,

    # realistic job titles
    "engineer": 2,
    "developer": 2,
    "data": 2,
    "software": 1,
    "fullstack": 2,
    "full-stack": 2
}

EXCLUDE = [
    "support",
    "customer",
    "writer",
    "assistant",
    "coordinator"
]


def score_job(job):
    text = (
        (job.get("title") or "") + " " +
        (job.get("description") or "")
    ).lower()

    score = 0

    for k, weight in KEYWORDS.items():
        if k in text:
            score += weight

    return score


def is_relevant(job):
    title = (job.get("title") or "").lower()

    for word in EXCLUDE:
        if word in title:
            return False

    return True


def process_jobs(jobs):
    processed = []

    for job in jobs:
        if not is_relevant(job):
            continue

        score = score_job(job)

        # allow weaker signals (important change)
        if score >= 2:
            job["score"] = score
            processed.append(job)

    processed.sort(key=lambda x: x["score"], reverse=True)

    print("Jobs after filtering:", len(processed))
    return processed
