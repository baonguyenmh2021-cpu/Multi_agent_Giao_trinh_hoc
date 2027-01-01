"""Local worker for the teaching queue; fixture answers, not LLM output."""
import os,time
from job_api import Store,worker_once
def main():
    store=Store(os.getenv('JOB_DB','jobs.db'))
    while True:
        if not worker_once(store):time.sleep(.5)
if __name__=='__main__':main()
