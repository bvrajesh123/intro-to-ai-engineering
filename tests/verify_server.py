import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add root dir to sys.path to import server
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import server

class TestServerOptimization(unittest.TestCase):

    @patch('server.requests.get')
    def test_fetch_aggregated_stock_data_parallel(self, mock_get):
        # Setup mock
        def side_effect(url, timeout=15):
            mock_resp = MagicMock()
            mock_resp.status_code = 200
            if "AAPL" in url:
                mock_resp.text = "AAPL Data"
            elif "GOOG" in url:
                mock_resp.text = "GOOG Data"
            elif "TSLA" in url:
                mock_resp.text = "TSLA Data"
            else:
                mock_resp.text = "Unknown"
            mock_resp.raise_for_status = lambda: None
            return mock_resp

        mock_get.side_effect = side_effect

        tickers = ["AAPL", "GOOG", "TSLA"]
        start = "2023-01-01"
        end = "2023-01-03"
        key = "test_key"

        results = server.fetch_aggregated_stock_data(tickers, start, end, key)

        # Verify results order
        self.assertEqual(results, ["AAPL Data", "GOOG Data", "TSLA Data"])

        # Verify calls
        self.assertEqual(mock_get.call_count, 3)

    @patch('server.requests.get')
    def test_api_report_integration(self, mock_get):
        # Test the endpoint logic via test_client (or mocking the internal function if we want to be faster)
        # But let's verify the endpoint actually uses the new function.

        # Mock fetch_aggregated_stock_data within server
        with patch('server.fetch_aggregated_stock_data') as mock_fetch:
            mock_fetch.return_value = ["MOCK 1", "MOCK 2"]

            with patch('server.create_openai_report') as mock_report:
                mock_report.return_value = "Report Content"

                with server.app.test_client() as client:
                    resp = client.post('/api/report', json={
                        "tickers": ["A", "B"],
                        "start_date": "2023-01-01",
                        "end_date": "2023-01-02",
                        "polygon_api_key": "k1",
                        "hf_token": "k2"
                    })

                    self.assertEqual(resp.status_code, 200)
                    data = resp.get_json()
                    self.assertEqual(data['report'], "Report Content")

                    # Verify fetch_aggregated_stock_data was called
                    mock_fetch.assert_called_once()
                    args, _ = mock_fetch.call_args
                    self.assertEqual(args[0], ["A", "B"])

if __name__ == '__main__':
    unittest.main()
