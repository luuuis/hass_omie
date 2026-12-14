"""Smoke test: run the integration in the Home Assistant image from docker-compose.yml.

Starts Home Assistant with Docker Compose, onboards an owner user, adds the OMIE
integration through its config flow and checks that the spot price sensors have
values for the current hour, today and (once published) tomorrow.

Talks to the real OMIE website, so it needs network access. Uses only the
standard library: run it with `uv run tests/smoke/smoke_test.py` or `python3`.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
PORT = int(os.environ.get("HA_SMOKE_PORT", "9124"))
BASE_URL = f"http://localhost:{PORT}"
CLIENT_ID = f"{BASE_URL}/"
COMPOSE = [
    "docker",
    "compose",
    "--project-name",
    "omie-smoke",
    "--project-directory",
    str(ROOT),
    "-f",
    str(ROOT / "docker-compose.yml"),
    "-f",
    str(ROOT / "tests/smoke/compose.yaml"),
]
# Optional extra Compose files (os.pathsep-separated), e.g. to add proxy settings.
for extra in filter(
    None, os.environ.get("HA_SMOKE_EXTRA_COMPOSE", "").split(os.pathsep)
):
    COMPOSE += ["-f", str(Path(extra).resolve())]

SENSORS = ["sensor.omie_spot_price_pt", "sensor.omie_spot_price_es"]

# OMIE publishes the next day's day-ahead prices at around 13:00 CET.
TOMORROW_PUBLISHED_AFTER_HOUR_CET = 14
CET = ZoneInfo("Europe/Madrid")

STARTUP_TIMEOUT = 300
SENSOR_TIMEOUT = 300


class SmokeTestError(Exception):
    pass


def log(msg: str) -> None:
    print(f"[smoke] {msg}", flush=True)


def request(
    method: str,
    path: str,
    *,
    token: str | None = None,
    json_body: Any = None,
    form: dict[str, str] | None = None,
) -> Any:
    headers = {}
    data = None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if json_body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(json_body).encode()
    elif form is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
        data = urllib.parse.urlencode(form).encode()

    req = urllib.request.Request(
        BASE_URL + path, data=data, headers=headers, method=method
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read()
        return json.loads(body) if body else None


def wait_for_home_assistant() -> None:
    log(f"Waiting for Home Assistant on {BASE_URL}")
    deadline = time.monotonic() + STARTUP_TIMEOUT
    while time.monotonic() < deadline:
        try:
            # Answers once onboarding is ready; before that the HTTP server is down.
            request("GET", "/api/onboarding")
            log("Home Assistant is up")
            return
        except urllib.error.URLError, ConnectionError, OSError:
            time.sleep(2)
    raise SmokeTestError("Home Assistant did not start in time")


def onboard() -> str:
    """Create the owner user and return an access token."""
    log("Onboarding owner user")
    result = request(
        "POST",
        "/api/onboarding/users",
        json_body={
            "client_id": CLIENT_ID,
            "name": "Smoke Test",
            "username": "smoke",
            "password": "smoke-test-password",
            "language": "en",
        },
    )
    tokens = request(
        "POST",
        "/auth/token",
        form={
            "grant_type": "authorization_code",
            "code": result["auth_code"],
            "client_id": CLIENT_ID,
        },
    )
    return tokens["access_token"]


def add_integration(token: str) -> None:
    log("Adding the OMIE integration")
    flow = request(
        "POST",
        "/api/config/config_entries/flow",
        token=token,
        json_body={"handler": "omie", "show_advanced_options": False},
    )
    if flow.get("type") != "form":
        raise SmokeTestError(f"Unexpected config flow start: {flow}")

    result = request(
        "POST",
        f"/api/config/config_entries/flow/{flow['flow_id']}",
        token=token,
        json_body={},
    )
    if result.get("type") != "create_entry":
        raise SmokeTestError(f"Config flow did not create an entry: {result}")


def is_number(value: Any) -> bool:
    try:
        float(value)
    except TypeError, ValueError:
        return False
    return True


def problems(state: dict[str, Any], expect_tomorrow: bool) -> list[str]:
    """Return what's wrong with a sensor state, or an empty list if it is good."""
    attrs = state.get("attributes", {})
    found = []
    if not is_number(state.get("state")):
        found.append(f"current hour state is {state.get('state')!r}")
    if not attrs.get("today_hours"):
        found.append("today_hours is empty")
    if not is_number(attrs.get("today_average")):
        found.append(f"today_average is {attrs.get('today_average')!r}")
    if expect_tomorrow:
        if not attrs.get("tomorrow_hours"):
            found.append("tomorrow_hours is empty")
        if not is_number(attrs.get("tomorrow_average")):
            found.append(f"tomorrow_average is {attrs.get('tomorrow_average')!r}")
    return found


def check_sensors(token: str) -> None:
    now_cet = datetime.now(CET)
    expect_tomorrow = now_cet.hour >= TOMORROW_PUBLISHED_AFTER_HOUR_CET
    log(
        f"It is {now_cet:%H:%M} CET: tomorrow's prices are "
        + ("expected" if expect_tomorrow else "not checked (not published yet)")
    )

    deadline = time.monotonic() + SENSOR_TIMEOUT
    remaining: dict[str, list[str]] = {s: ["not checked yet"] for s in SENSORS}
    while remaining and time.monotonic() < deadline:
        for entity_id in list(remaining):
            try:
                state = request("GET", f"/api/states/{entity_id}", token=token)
            except urllib.error.HTTPError as err:
                if err.code != 404:
                    raise
                remaining[entity_id] = ["entity does not exist yet"]
                continue

            found = problems(state, expect_tomorrow)
            if found:
                remaining[entity_id] = found
                continue

            attrs = state["attributes"]
            log(
                f"OK {entity_id}: now={state['state']} "
                f"{state['attributes'].get('unit_of_measurement', '')}, "
                f"today_average={attrs['today_average']}, "
                f"tomorrow_average={attrs.get('tomorrow_average')}"
            )
            del remaining[entity_id]
        if remaining:
            time.sleep(5)

    if remaining:
        details = "; ".join(f"{e}: {', '.join(p)}" for e, p in remaining.items())
        raise SmokeTestError(f"Sensors not ready in time: {details}")


def compose(*args: str, check: bool = True) -> None:
    subprocess.run([*COMPOSE, *args], check=check)


def main() -> int:
    log("Starting Home Assistant from docker-compose.yml")
    compose("up", "--detach")
    try:
        wait_for_home_assistant()
        token = onboard()
        add_integration(token)
        check_sensors(token)
    except (SmokeTestError, OSError, KeyError, ValueError) as err:
        log(f"FAILED: {err}")
        log("Home Assistant logs:")
        compose("logs", "--no-color", "--tail", "200", check=False)
        return 1
    finally:
        compose("down", "--volumes", check=False)
    log("PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
