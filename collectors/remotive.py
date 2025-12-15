import requests

API_URL = "https://remotive.com/api/remote-jobs"

def fetch_remotive():
    response = requests.get(API_URL)
    data = response.json()

    jobs = []

    for job in data.get("jobs", []):
        jobs.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("candidate_required_location"),
            "apply_url": job.get("url"),
            "tags": job.get("tags", []),
        })

    return jobs
