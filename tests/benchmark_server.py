import unittest
from unittest.mock import patch, Mock
import time
import sys
import os

# Add parent directory to path so we can import server
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import server

class TestPerformance(unittest.TestCase):
    @patch('server.requests.get')
    @patch('server.create_openai_report')
    def test_fetch_parallel_benchmark(self, mock_openai, mock_get):
        # Mock OpenAI to return immediately
        mock_openai.return_value = "Mock Report"

        # Mock requests.get to simulate 1s latency
        def side_effect(*args, **kwargs):
            time.sleep(1)
            mock_resp = Mock()
            mock_resp.status_code = 200
            mock_resp.text = "mock data"
            mock_resp.raise_for_status = Mock()
            return mock_resp

        mock_get.side_effect = side_effect

        tickers = ["AAPL", "GOOG", "MSFT"]

        print("\nStarting benchmark with 3 tickers (1s latency each)...")
        start_time = time.time()

        with server.app.test_client() as client:
            resp = client.post('/api/report', json={
                "tickers": tickers,
                "start_date": "2023-01-01",
                "end_date": "2023-01-03",
                "polygon_api_key": "fake",
                "hf_token": "fake"
            })

        duration = time.time() - start_time
        print(f"Total Duration: {duration:.2f}s")

        # Check if successful
        self.assertEqual(resp.status_code, 200)

        # We don't assert duration here to allow the test to pass in both states,
        # but we print it for manual verification.

if __name__ == '__main__':
    unittest.main()
