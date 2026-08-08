from apscheduler.schedulers.blocking import BlockingScheduler

from app.scheduler.collector_job import collect_and_store


def main():
    scheduler = BlockingScheduler()

    scheduler.add_job(
        collect_and_store,
        "interval",
        seconds= 10
    )

    print("Scheduler started...")

    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        print("Scheduler stopped.")


if __name__ == "__main__":
    main()
