from apscheduler.schedulers.blocking import BlockingScheduler
from database import SessionLocal
import qb_client

scheduler = BlockingScheduler()


@scheduler.scheduled_job("interval", minutes=60)
def scheduled_sync():
    db = SessionLocal()
    try:
        qb_client.sync_all(db)
    finally:
        db.close()
    print("Scheduled QuickBooks sync completed")


if __name__ == "__main__":
    scheduler.start()
