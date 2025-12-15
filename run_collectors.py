from collectors.remoteok import fetch_remoteok
from collectors.remotive import fetch_remotive
from normalizer.normalize import normalize_job
from database.db import SessionLocal, engine
from database.models import Job, Base

Base.metadata.create_all(bind=engine)
db = SessionLocal()

def save_jobs(jobs, source):
    for job in jobs:
        data = normalize_job(job, source)
        exists = db.query(Job).filter_by(apply_url=data["apply_url"]).first()
        if not exists:
            db.add(Job(**data))
    db.commit()

if __name__ == "__main__":
    save_jobs(fetch_remoteok(), "RemoteOK")
    save_jobs(fetch_remotive(), "Remotive")
    print("✅ Job collection complete.")
