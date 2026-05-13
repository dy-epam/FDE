"""Web entrypoint for Apex ETA pipeline."""

from __future__ import annotations

from dataclasses import asdict, is_dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Optional

import uvicorn
from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from apex_eta_agent.crm_client import FixtureCrmClient
from apex_eta_agent.enums import Channel
from apex_eta_agent.pipeline import run_intake_pipeline


app = FastAPI(title="Apex ETA Agent API", version="0.1.0")

INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Apex ETA Agent</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
    h1 { margin-bottom: 0.5rem; }
    form { display: grid; gap: 0.75rem; }
    label { font-weight: 600; }
    input, select, textarea, button { font-size: 1rem; padding: 0.5rem; }
    textarea { min-height: 120px; resize: vertical; }
    button { width: fit-content; cursor: pointer; }
    pre { background: #f6f8fa; padding: 1rem; border-radius: 6px; overflow-x: auto; }
  </style>
</head>
<body>
  <h1>Apex ETA Agent</h1>
  <p>Demo web entrypoint for running the ETA pipeline via <code>/run</code>.</p>

  <form id="pipeline-form">
    <div>
      <label for="raw_message">Message</label><br />
      <textarea id="raw_message" name="raw_message" required>ETA for ORD-12345?</textarea>
    </div>
    <div>
      <label for="scenario">Scenario</label><br />
      <select id="scenario" name="scenario">
        <option value="standard">standard</option>
        <option value="low_confidence">low_confidence</option>
        <option value="exception_failed">exception_failed</option>
        <option value="exception_diverted">exception_diverted</option>
        <option value="not_dispatched">not_dispatched</option>
        <option value="stale_crm">stale_crm</option>
        <option value="no_order_number">no_order_number</option>
        <option value="repeat_contact">repeat_contact</option>
        <option value="exception_damage">exception_damage</option>
      </select>
    </div>
    <div>
      <label for="channel">Channel</label><br />
      <select id="channel" name="channel">
        <option value="">(auto)</option>
        <option value="sms">sms</option>
        <option value="email" selected>email</option>
        <option value="web_chat">web_chat</option>
        <option value="phone_assist">phone_assist</option>
        <option value="unknown">unknown</option>
      </select>
    </div>
    <div>
      <label for="customer_id">Customer ID</label><br />
      <input id="customer_id" name="customer_id" value="CUST-001" />
    </div>
    <button type="submit">Run Pipeline</button>
  </form>

  <h2>Response</h2>
  <pre id="result">No request yet.</pre>

  <script>
    const form = document.getElementById("pipeline-form");
    const result = document.getElementById("result");

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const payload = {
        raw_message: document.getElementById("raw_message").value,
        scenario: document.getElementById("scenario").value,
        channel: document.getElementById("channel").value || null,
        customer_id: document.getElementById("customer_id").value || null
      };

      result.textContent = "Loading...";
      try {
        const response = await fetch("/run", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });
        const data = await response.json();
        result.textContent = JSON.stringify(data, null, 2);
      } catch (error) {
        result.textContent = String(error);
      }
    });
  </script>
</body>
</html>
"""


class RunPipelineRequest(BaseModel):
    raw_message: str = Field(..., min_length=1)
    scenario: str = Field(default="standard")
    channel: Optional[str] = Field(default=None)
    customer_id: Optional[str] = Field(default=None)


def _normalize(value: Any) -> Any:
    if is_dataclass(value):
        return _normalize(asdict(value))
    if isinstance(value, dict):
        return {key: _normalize(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_normalize(item) for item in value]
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    return value


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return INDEX_HTML


@app.post("/run")
def run_pipeline(payload: RunPipelineRequest) -> dict[str, Any]:
    try:
        crm = FixtureCrmClient(payload.scenario)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    parsed_channel: Optional[Channel] = None
    if payload.channel:
        try:
            parsed_channel = Channel(payload.channel)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=f"Unsupported channel: {payload.channel}") from exc

    result = run_intake_pipeline(
        raw_message=payload.raw_message,
        crm=crm,
        channel=parsed_channel,
        customer_id=payload.customer_id,
    )
    return _normalize(result)


def main() -> None:
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=False)


if __name__ == "__main__":
    main()
