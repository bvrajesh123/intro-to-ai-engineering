from js import document, fetch
import asyncio, json, dates
from pyscript import ffi

TICKERS = []

def q(sel): 
    return document.querySelector(sel)

def render_tickers():
    div = q('.ticker-choice-display')
    div.innerHTML = ''
    for t in TICKERS:
        span = document.createElement('span')
        span.textContent = t
        span.classList.add('ticker')
        div.appendChild(span)
    print(f"Rendered TICKERS: {TICKERS}")
async def fetch_report():
    print("Fetching report for tickers:", TICKERS)
    payload = {
        "tickers": TICKERS,
        "start_date": dates.start_date,
        "end_date": dates.end_date
    }
    print("Payload:", payload)
    print(json.dumps(payload))
    resp = await fetch("/api/report", {
        "method": "POST",
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload)
    })
    print("Response status:", resp.status)
    try:
        text = await resp.text()   # get raw text
        print("Raw response:", text)

        # Try parsing JSON
        data = json.loads(text)
        print("Parsed JSON:", data)
        return data
    except Exception as e:
        print("Error parsing JSON:", e)
        return {"error": str(e)}

def render_report(report):
    print("Rendering report:", report)
    q('.loading-panel').style.display = 'none'
    out = q('.output-panel')

    # If it's a dict, pretty‑print it
    if isinstance(report, dict):
        report_str = json.dumps(report, indent=2)
        print("Report as string:", report_str)
        out.innerHTML = f"<h2>Your Report 😜</h2><pre>{report_str}</pre>"
    else:
        out.innerHTML = f"<h2>Your Report 😜</h2><p>{report}</p>"

    out.style.display = 'flex'

async def on_generate(evt=None):
    print(f"TICKERS list size before API call: {len(TICKERS)}")
    q('.action-panel').style.display = 'none'
    q('.loading-panel').style.display = 'flex'
    q('#api-message').innerText = "Querying server..."
    try:
        report = await fetch_report()
        render_report(report)
    except Exception as e:
        q('#api-message').innerText = f"Error: {e}"

def setup_ui():
    input_el = q('#ticker-input')
    add_btn = q('#add-btn')
    gen_btn = q('.generate-report-btn')

    print("setup_ui running")
    print("add_btn:", add_btn)


    def on_add_click(evt):
        print("+ clicked")
        
        val = input_el.value.strip().upper()
        if len(val) >= 3 and val not in TICKERS and len(TICKERS) < 3:
            TICKERS.append(val)
            input_el.value = ''
            render_tickers()
            gen_btn.disabled = False
            
    on_add_click_proxy = ffi.create_proxy(on_add_click)
    on_generate_proxy = ffi.create_proxy(lambda e: (e.preventDefault(),(asyncio.ensure_future(on_generate(e)))))
    add_btn.addEventListener("click", on_add_click_proxy)
    gen_btn.addEventListener("click", on_generate_proxy)


    gen_btn.disabled = True
    render_tickers()


setup_ui()
