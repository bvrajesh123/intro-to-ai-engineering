from __future__ import annotations

import os
from typing import List

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()  # load .env for local dev

app = Flask(__name__)

@app.route('/', defaults={'filename': 'index.html'})
@app.route('/<path:filename>')
def serve_static(filename):
    print("Serving static file:", filename)
    root_dir = os.path.dirname(os.path.abspath(__file__))
    print("Root dir:", root_dir)
    return send_from_directory(root_dir, filename)

POLYGON_KEY = os.getenv("POLYGON_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

def fetch_polygon_for_ticker(ticker: str, start_date: str, end_date: str) -> str:
    url = (
        f"https://api.polygon.io/v2/aggs/ticker/{ticker}/range/1/day/"
        f"{start_date}/{end_date}?apiKey={POLYGON_KEY}"
    )
    r = requests.get(url, timeout=15)
    r.raise_for_status()
    print("Polygon raw response:", r.text)
    return r.text

def create_openai_report(data: str) -> str:
    # Using Hugging Face Inference Router via OpenAI SDK-compatible interface
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=HF_TOKEN,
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

@app.route("/api/report", methods=["GET","POST"])

def api_report():
    print("called api report")
    try:
        if request.method == "GET":
            return jsonify({"error": "Use POST with JSON body"}), 405
        # Flask is failing to read the JSON, so we read the raw data
        raw_body_text = request.get_data(as_text=True)
        print("RAW BODY RECEIVED:", raw_body_text)
        
        # Now, manually try to parse it (this is what get_json should do)
        body = json.loads(raw_body_text)
        
    except Exception as e:
        # If the manual load fails, we print the raw body and return an error
        print(f"ERROR: Manual JSON parse failed: {e}")
        return jsonify({"error": f"Failed to parse data: {raw_body_text}"}), 400
    # -----------------------------------------------------------------
    
    # OLD CODE (REMAINS THE SAME, BUT NOW USES OUR MANUALLY PARSED 'body')
    tickers: List[str] = body.get("tickers", [])
    start_date = body.get("start_date")
    end_date = body.get("end_date")

    if not tickers:
        return jsonify({"error": "no tickers provided"}), 400
    if not POLYGON_KEY or not HF_TOKEN:
        return jsonify({"error": "server missing API keys"}), 500
    if not start_date or not end_date:
        return jsonify({"error": "missing date range"}), 400

    try:
        pieces = []
        for t in tickers:
            pieces.append(fetch_polygon_for_ticker(t, start_date, end_date))

        data = "\n".join(pieces)
        print("Fetched data:", data)
        report = create_openai_report(data)
        print("Generated report:", report)
        return jsonify({"report": str(report)})
    except requests.HTTPError as e:
        return jsonify({"error": f"Polygon API error: {e}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500




if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
