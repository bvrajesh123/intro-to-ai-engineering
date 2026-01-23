import time
import sys
import os

# Add parent directory to path so we can import server
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import server

# Mock the fetch_polygon_for_ticker function
def mock_fetch_polygon_for_ticker(ticker, start_date, end_date, api_key):
    time.sleep(0.5) # Simulate latency
    return f"Data for {ticker}"

# Monkeypatch
original_fetch = server.fetch_polygon_for_ticker
server.fetch_polygon_for_ticker = mock_fetch_polygon_for_ticker

def run_benchmark():
    tickers = ["AAPL", "GOOG", "MSFT"]
    start_time = time.time()

    # Call the function we want to optimize
    results = server.fetch_all_tickers(tickers, "2023-01-01", "2023-01-03", "dummy_key")

    end_time = time.time()
    duration = end_time - start_time

    print(f"Time taken: {duration:.4f} seconds")
    print(f"Results: {results}")

    # Verification
    expected_results = [f"Data for {t}" for t in tickers]
    if results != expected_results:
        print("ERROR: Results do not match expected order!")
        sys.exit(1)

    return duration

if __name__ == "__main__":
    duration = run_benchmark()

    # We can pass an expected max duration as an argument to assert performance
    if len(sys.argv) > 1:
        max_duration = float(sys.argv[1])
        if duration > max_duration:
            print(f"FAIL: Duration {duration:.4f}s exceeded max {max_duration}s")
            sys.exit(1)
        else:
            print(f"PASS: Duration {duration:.4f}s within max {max_duration}s")
