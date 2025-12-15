def normalize_job(data, source):
    return {
        "title": data.get("title", "").strip(),
        "company": data.get("company", "").strip(),
        "location": data.get("location", "Remote"),
        "tags": ",".join(data.get("tags", [])),
        "apply_url": data.get("apply_url"),
        "source": source,
    }
