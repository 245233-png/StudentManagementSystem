import time
import asyncio
from concurrent.futures import ThreadPoolExecutor


# Simulated jobs
def save_student():
    time.sleep(2)
    return "Student saved successfully"


def calculate_grade():
    time.sleep(2)
    return "Grade calculated successfully"


def prepare_report():
    time.sleep(2)
    return "Report prepared successfully"


def send_notification():
    time.sleep(2)
    return "Notification sent successfully"


# Sequential processing
def run_sequential():
    start = time.time()

    results = [
        save_student(),
        calculate_grade(),
        prepare_report(),
        send_notification()
    ]

    elapsed = time.time() - start
    return results, elapsed


# Threading processing
def run_threading():
    start = time.time()

    with ThreadPoolExecutor(max_workers=4) as executor:
        jobs = [
            executor.submit(save_student),
            executor.submit(calculate_grade),
            executor.submit(prepare_report),
            executor.submit(send_notification)
        ]

        results = [job.result() for job in jobs]

    elapsed = time.time() - start
    return results, elapsed


# Async job functions
async def async_job(message):
    await asyncio.sleep(2)
    return message


# Asyncio processing
async def run_asyncio():
    start = time.time()

    results = await asyncio.gather(
        async_job("Student saved successfully"),
        async_job("Grade calculated successfully"),
        async_job("Report prepared successfully"),
        async_job("Notification sent successfully")
    )

    elapsed = time.time() - start
    return results, elapsed


def process_jobs(mode):

    if mode == "sequential":
        return run_sequential()

    elif mode == "threading":
        return run_threading()

    elif mode == "asyncio":
        return asyncio.run(run_asyncio())

    else:
        raise ValueError("Invalid mode")