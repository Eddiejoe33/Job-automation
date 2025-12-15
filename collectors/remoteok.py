import requests
from bs4 import BeautifulSoup

URL = "https://remoteok.com/remote-dev-jobs"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def fetch_remoteok():
    response = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    for row in soup.select("tr.job"):
        title = row.select_one("h2")
        company = row.select_one(".companyLink")
        link = row.get("data-href")

        if title and company and link:
            jobs.append({
                "title": title.text.strip(),
                "company": company.text.strip(),
                "apply_url": "https://remoteok.com" + link,
                "tags": [tag.text for tag in row.select(".tag")],
            })

    return jobs
