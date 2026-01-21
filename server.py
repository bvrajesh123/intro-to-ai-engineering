from __future__ import annotations

import os
import json
from typing import List
import concurrent.futures

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # load .env for local dev

app = Flask(__name__)
CORS(app) # Enable CORS just in case

POLYGON_KEY = os.getenv("POLYGON_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

def fetch_polygon_for_ticker(ticker: str, start_date: str, end_date: str, api_key: str) -> str:
    if not api_key:
        raise ValueError("POLYGON_API_KEY is missing")

    url = (
        f"https://api.polygon.io/v2/aggs/ticker/{ticker}/range/1/day/"
        f"{start_date}/{end_date}?apiKey={api_key}"
    )
    r = requests.get(url, timeout=15)
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        # Avoid leaking the API key in the error message
        print(f"Polygon API error status: {r.status_code}")
        if r.status_code == 401:
            raise ValueError("Polygon API key is invalid or unauthorized")
        elif r.status_code == 403:
             raise ValueError("Polygon API key does not have access to this resource")
        else:
             raise ValueError(f"Polygon API returned status {r.status_code}")

    print("Polygon raw response:", r.text)
    return r.text

def fetch_all_stock_data(tickers: List[str], start_date: str, end_date: str, api_key: str) -> str:
    # Use ThreadPoolExecutor to fetch data in parallel
    # This significantly reduces wait time when multiple tickers are requested
    # as we don't have to wait for each API call to finish before starting the next.
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        future_to_ticker = {
            executor.submit(fetch_polygon_for_ticker, t, start_date, end_date, api_key): t
            for t in tickers
        }
        for future in concurrent.futures.as_completed(future_to_ticker):
            ticker = future_to_ticker[future]
            try:
                data = future.result()
                results[ticker] = data
            except Exception as exc:
                print(f"{ticker} generated an exception: {exc}")
                # We could choose to fail hard here, or just omit the data.
                # Re-raising ensures the error handling in api_report catches it.
                raise exc

    # Assemble the results in the original order of tickers
    pieces = [results[t] for t in tickers if t in results]
    return "\n".join(pieces)

def create_openai_report(data: str, api_key: str) -> str:
    if not api_key:
        raise ValueError("HF_TOKEN is missing")

    # Using Hugging Face Inference Router via OpenAI SDK-compatible interface
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=api_key,
    )
    messages = [
        {
            "role": "system",
            "content": (
                "You are a trading guru. Given data on share prices over the past 3 days, "
                "write a report of no more than 150 words describing the stock's performance "
                "and recommending whether to buy, hold or sell."
            ),
        },
        {"role": "user", "content": data},
    ]

    resp = client.chat.completions.create(
        model="moonshotai/Kimi-K2-Instruct-0905",
        messages=messages,
        max_tokens=250,
        temperature=0.7,
    )
    # OpenAI v1-style response
    content = resp.choices[0].message.content
    return content or ""

@app.route("/api/report", methods=["GET", "POST"])
def api_report():
    print("called api report")
    try:
        if request.method == "GET":
            return jsonify({"error": "Use POST with JSON body"}), 405

        # Try to get JSON from Flask first
        body = request.get_json()
        if body is None:
            # Fallback to manual parsing if needed
            raw_body_text = request.get_data(as_text=True)
            print("RAW BODY RECEIVED:", raw_body_text)
            body = json.loads(raw_body_text)

    except Exception as e:
        print(f"ERROR: JSON parse failed: {e}")
        return jsonify({"error": f"Failed to parse data: {e}"}), 400

    tickers: List[str] = body.get("tickers", [])
    start_date = body.get("start_date")
    end_date = body.get("end_date")

    # Allow client to override keys
    global POLYGON_KEY, HF_TOKEN
    client_polygon_key = body.get("polygon_api_key")
    client_hf_token = body.get("hf_token")

    # Use client keys if provided, otherwise stick to env (or previous)
    # Note: modifying global vars is not thread-safe for concurrent requests with different keys,
    # but for this simple app it works. Ideally pass keys to functions.
    # A better approach is to pass keys as arguments.
    current_polygon_key = client_polygon_key if client_polygon_key else POLYGON_KEY
    current_hf_token = client_hf_token if client_hf_token else HF_TOKEN

    if not tickers:
        return jsonify({"error": "no tickers provided"}), 400
    if not current_polygon_key or not current_hf_token:
        return jsonify({"error": "server missing API keys"}), 500
    if not start_date or not end_date:
        return jsonify({"error": "missing date range"}), 400

    try:
        data = fetch_all_stock_data(tickers, start_date, end_date, current_polygon_key)
        print("Fetched data:", data)
        report = create_openai_report(data, current_hf_token)
        print("Generated report:", report)
        return jsonify({"report": str(report)})
    except ValueError as e:
        # Catch our sanitized errors
        return jsonify({"error": f"Polygon API error: {str(e)}"}), 502
    except requests.RequestException as e:
        # Catch other connection errors (timeouts, etc)
        return jsonify({"error": "Failed to connect to Polygon API"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Serve static files last to ensure API routes take precedence
@app.route('/', defaults={'filename': 'index.html'})
@app.route('/<path:filename>')
def serve_static(filename):
    print("Serving static file:", filename)
    root_dir = os.path.dirname(os.path.abspath(__file__))
    # print("Root dir:", root_dir)
    return send_from_directory(root_dir, filename)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
