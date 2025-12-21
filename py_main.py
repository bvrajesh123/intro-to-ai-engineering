from js import document, fetch, window
import asyncio, json, dates
from pyodide.ffi import create_proxy

print("PyScript starting execution...")

TICKERS = []

def q(sel):
    return document.querySelector(sel)

def render_tickers():
    print(f"Rendering tickers: {TICKERS}")
    div = q('.ticker-choice-display')
    div.innerHTML = ''
    for t in TICKERS:
        span = document.createElement('span')
        span.textContent = t
        span.classList.add('ticker')
        div.appendChild(span)

async def fetch_report():
    print("Fetching report for tickers:", TICKERS)

    # Get optional API keys from the UI
    poly_key = q('#polygon-key').value.strip()
    hf_token = q('#hf-token').value.strip()

    payload = {
        "tickers": TICKERS,
        "start_date": dates.start_date,
        "end_date": dates.end_date
    }

    if poly_key:
        payload["polygon_api_key"] = poly_key
    if hf_token:
        payload["hf_token"] = hf_token

    print("Payload sent (keys hidden):", {k:v for k,v in payload.items() if "key" not in k and "token" not in k})

    resp = await fetch("/api/report", {
        "method": "POST",
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload)
    })
    print("Response status:", resp.status)

    # Handle API Key Errors (502 usually means upstream API failed, 500 means server config missing)
    if resp.status == 502 or resp.status == 500:
        # Check if it is a key issue
        try:
            err_text = await resp.text()
            err_data = json.loads(err_text)
            err_msg = err_data.get("error", "")
            if "key" in err_msg.lower() or "missing" in err_msg.lower() or "unauthorized" in err_msg.lower():
                # Show API Config Panel
                q('#api-config').style.display = 'block'
                raise Exception(f"API Key Error: {err_msg}")
            else:
                raise Exception(f"Server Error: {err_msg}")
        except Exception as e:
             # Fallback if JSON parse fails or other error
             # If we already identified it as a key error (raised above), re-raise
             if "API Key Error" in str(e):
                 raise e
             # Otherwise show generic
             q('#api-config').style.display = 'block' # Assume it might be keys if 502/500
             raise Exception(f"API Error: {resp.status}")

    if not resp.ok:
        raise Exception(f"HTTP Error: {resp.status}")

    try:
        text = await resp.text()
        data = json.loads(text)
        return data
    except Exception as e:
        print("Error parsing JSON:", e)
        return {"error": str(e)}

def render_report(report):
    print("Rendering report:", report)
    q('.loading-panel').style.display = 'none'
    q('#api-message').innerText = "Vibing with the Algo... 🤖" # Reset message

    out = q('.output-panel')
    out.innerHTML = '' # Clear previous

    if isinstance(report, dict) and "report" in report:
        # Clean up the report text a bit if needed
        content = report["report"]
        # Basic markdown-ish formatting for headers
        content = content.replace("###", "").replace("**", "")

        heading = document.createElement('h2')
        heading.innerText = "Your Report 😜"
        out.appendChild(heading)

        p = document.createElement('p')
        p.innerText = content
        out.appendChild(p)
    else:
        # Error or weird format
        out.innerHTML = (
            "<h2>Keys Invalid 💀</h2>"
            "<p>Please replace your Polygon and Hugging Face API keys in the settings below to continue.</p>"
            f"<pre>{json.dumps(report, indent=2)}</pre>"
        )
        # Ensure config panel is visible if we hit this state (likely an error report)
        q('#api-config').style.display = 'block'
        q('.action-panel').style.display = 'block'

    out.style.display = 'flex'

async def on_generate(evt=None):
    if evt:
        evt.preventDefault()

    if not TICKERS:
        return

    q('.action-panel').style.display = 'none' # Hide input to show loading
    # Actually, let's keep action panel but maybe disable buttons?
    # The design usually swaps panels. Let's stick to swapping.

    q('.loading-panel').style.display = 'flex'
    q('.output-panel').style.display = 'none'
    q('#api-message').innerText = "Querying the Matrix..."

    try:
        report = await fetch_report()
        # If successful, hide config if it was open
        q('#api-config').style.display = 'none'
        render_report(report)
    except Exception as e:
        q('.loading-panel').style.display = 'none'
        q('.action-panel').style.display = 'block' # Show input again so they can retry

        # If it was an API error, the config panel is already set to display='block' in fetch_report
        # We just need to show the error message somewhere visible or relying on the panel text
        print(f"Caught error: {e}")
        alert_msg = f"Error: {str(e)}"
        # window.alert(alert_msg) # Alert is annoying, maybe just log or small text
        q('#api-message').innerText = alert_msg # Re-use this div if visible, but we hid loading panel
        # Let's create an error toast or just append to action panel?
        # For now, the API Config panel appearing is the main feedback.

def setup_ui():
    print("setup_ui called")
    input_el = q('#ticker-input')
    add_btn = q('#add-btn')
    gen_btn = q('.generate-report-btn')
    retry_btn = q('#retry-btn')

    def on_add_click(evt):
        print("Add clicked")
        val = input_el.value.strip().upper()
        if len(val) >= 1 and val not in TICKERS and len(TICKERS) < 3:
            TICKERS.append(val)
            input_el.value = ''
            render_tickers()
            gen_btn.disabled = False

    def handle_generate_click(e):
        e.preventDefault()
        asyncio.ensure_future(on_generate(e))

    def handle_retry_click(e):
        # Retry is essentially the same as generate, but we stay in the action panel
        # and we expect the keys to be there now.
        e.preventDefault()
        asyncio.ensure_future(on_generate(e))

    on_add_click_proxy = create_proxy(on_add_click)
    on_generate_proxy = create_proxy(handle_generate_click)
    on_retry_proxy = create_proxy(handle_retry_click)

    add_btn.addEventListener("click", on_add_click_proxy)
    gen_btn.addEventListener("click", on_generate_proxy)
    retry_btn.addEventListener("click", on_retry_proxy)


    gen_btn.disabled = True
    render_tickers()

setup_ui()
print("PyScript init complete")
