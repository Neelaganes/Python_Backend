import time
import requests

BASE_URL = "http://127.0.0.1:8000"


def benchmark(endpoint: str, runs: int = 5) -> float:
    url = f"{BASE_URL}{endpoint}"
    times = []

    print(f"Benchmarking {endpoint} ({runs} runs)...")
    for i in range(1, runs + 1):
        start = time.perf_counter()
        response = requests.get(url)
        response.raise_for_status()
        elapsed = time.perf_counter() - start

        times.append(elapsed)
        print(f"  Run {i}: {elapsed:.2f}s")

    average_time = sum(times) / len(times)
    print(f"Average time for {endpoint}: {average_time:.2f}s\n")
    return average_time


def main():
    sync_avg = benchmark("/products/sync")
    async_avg = benchmark("/products/async")

    improvement = ((sync_avg - async_avg) / sync_avg) * 100

    print("Benchmark Summary")
    print("-----------------")
    print(f"Sync average : {sync_avg:.2f}s")
    print(f"Async average: {async_avg:.2f}s")
    print(f"Improvement  : {improvement:.2f}%")


if __name__ == "__main__":
    main()
