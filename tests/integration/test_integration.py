"""Integration test: the integration works in the Home Assistant image from docker-compose.yml.

Adds the OMIE integration through its config flow and checks that the spot price
sensors have values for the current hour, today and (once published) tomorrow.
Talks to the real OMIE website, so it needs network access.

Run with: uv run --only-group integration-test pytest tests/integration
"""

from __future__ import annotations

import contextlib
from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo

import pytest
import requests

# OMIE publishes the next day's day-ahead prices at around 13:00 CET.
TOMORROW_PUBLISHED_AFTER_HOUR_CET = 14
CET = ZoneInfo("Europe/Madrid")

SENSOR_TIMEOUT = 300.0


@pytest.fixture(scope="session")
def omie_entry(ha: requests.Session, ha_url: str) -> dict[str, Any]:
    """Add the OMIE integration through its (single-step) config flow."""
    flow = ha.post(
        f"{ha_url}/api/config/config_entries/flow",
        json={"handler": "omie", "show_advanced_options": False},
    )
    flow.raise_for_status()
    assert flow.json()["type"] == "form"

    result = ha.post(
        f"{ha_url}/api/config/config_entries/flow/{flow.json()['flow_id']}", json={}
    )
    result.raise_for_status()
    assert result.json()["type"] == "create_entry"
    return result.json()


def is_number(value: Any) -> bool:
    try:
        float(value)
    except TypeError, ValueError:
        return False
    return True


def problems(state: dict[str, Any] | None, expect_tomorrow: bool) -> list[str]:
    """Return what's wrong with a sensor state, or an empty list if it is good."""
    if state is None:
        return ["entity does not exist"]
    attrs = state["attributes"]
    found = []
    if not is_number(state["state"]):
        found.append(f"current hour state is {state['state']!r}")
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


@pytest.mark.usefixtures("omie_entry")
@pytest.mark.parametrize(
    "entity_id", ["sensor.omie_spot_price_pt", "sensor.omie_spot_price_es"]
)
def test_sensor_has_prices(
    entity_id: str, ha: requests.Session, ha_url: str, docker_services
) -> None:
    expect_tomorrow = datetime.now(CET).hour >= TOMORROW_PUBLISHED_AFTER_HOUR_CET

    def get_state() -> dict[str, Any] | None:
        resp = ha.get(f"{ha_url}/api/states/{entity_id}")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()

    # Wait for the first OMIE fetch, then assert once more for a precise message.
    with contextlib.suppress(Exception):  # pytest-docker raises a bare Exception
        docker_services.wait_until_responsive(
            check=lambda: not problems(get_state(), expect_tomorrow),
            timeout=SENSOR_TIMEOUT,
            pause=5.0,
        )
    state = get_state()
    assert not problems(state, expect_tomorrow), state
