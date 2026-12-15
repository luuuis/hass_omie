"""Integration test: the integration works in the Home Assistant image from docker-compose.yml.

Adds the OMIE integration through its config flow and checks that the spot price
sensors have values for the current hour, today and (once published) tomorrow.
Talks to the real OMIE website, so it needs network access.

Run with: uv run --only-group integration-test pytest -p no:pytest_homeassistant tests/integration
"""

from __future__ import annotations

import contextlib
from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo

import pytest
import requests
from dirty_equals import HasLen, IsNumber, IsStr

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


# Sensor states are strings; the current hour's price must parse as a number.
NUMERIC_STATE = IsStr(regex=r"-?\d+(\.\d+)?")


def expected_values(expect_tomorrow: bool) -> dict[str, Any]:
    """A price for the current hour, today and, if expected, tomorrow."""
    expected = {
        "state": NUMERIC_STATE,
        "today_hours": HasLen(1, ...),
        "today_average": IsNumber,
    }
    if expect_tomorrow:
        expected |= {"tomorrow_hours": HasLen(1, ...), "tomorrow_average": IsNumber}
    return expected


def observed_values(state: dict[str, Any] | None, keys: list[str]) -> dict[str, Any]:
    """Pick the checked values out of a state, as a plain dict for pytest's diff."""
    if state is None:
        return {"state": "<entity does not exist>"}
    values = {"state": state["state"]} | state["attributes"]
    return {key: values.get(key) for key in keys}


@pytest.mark.usefixtures("omie_entry")
@pytest.mark.parametrize(
    "entity_id", ["sensor.omie_spot_price_pt", "sensor.omie_spot_price_es"]
)
def test_sensor_has_prices(
    entity_id: str, ha: requests.Session, ha_url: str, docker_services
) -> None:
    expected = expected_values(
        expect_tomorrow=datetime.now(CET).hour >= TOMORROW_PUBLISHED_AFTER_HOUR_CET
    )

    def get_state() -> dict[str, Any] | None:
        resp = ha.get(f"{ha_url}/api/states/{entity_id}")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()

    def observed() -> dict[str, Any]:
        return observed_values(get_state(), list(expected))

    # Wait for the first OMIE fetch, then assert once more for pytest's diff.
    with contextlib.suppress(Exception):  # pytest-docker raises a bare Exception
        docker_services.wait_until_responsive(
            check=lambda: observed() == expected,
            timeout=SENSOR_TIMEOUT,
            pause=5.0,
        )
    assert observed() == expected
