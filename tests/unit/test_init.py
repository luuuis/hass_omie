"""Tests for setting up the OMIE config entry."""

from __future__ import annotations

from datetime import date, timedelta
from types import SimpleNamespace
from unittest.mock import patch

import pytest
from aiohttp import ClientConnectionError
from freezegun.api import FrozenDateTimeFactory
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.util import utcnow
from pytest_homeassistant.common import (
    MockConfigEntry,
    async_fire_time_changed,
)

from custom_components.omie._vendor.pyomie.model import OMIEResults
from custom_components.omie.const import DOMAIN

# 13:00 CET, before the day-ahead results come out at 13:30, so only today's and
# yesterday's results are fetched.
NOW = "2026-12-15T12:00:00+00:00"


async def _omie_down(session, market_date: date):
    raise ClientConnectionError("OMIE is down")


async def _omie_up(session, market_date: date) -> OMIEResults:
    return OMIEResults(
        updated_at=utcnow(),
        market_date=market_date,
        contents=SimpleNamespace(pt_spot_price=[100.0] * 96, es_spot_price=[90.0] * 96),
        raw="",
    )


@pytest.mark.freeze_time(NOW)
async def test_setup_retried_when_omie_is_down(
    hass: HomeAssistant, freezer: FrozenDateTimeFactory
) -> None:
    """If OMIE is unreachable at startup the entry is retried, not failed for good."""
    entry = MockConfigEntry(domain=DOMAIN, data={})
    entry.add_to_hass(hass)

    with patch("custom_components.omie.coordinator.pyomie_spot", _omie_down):
        await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.SETUP_RETRY
    assert hass.states.get("sensor.omie_spot_price_pt") is None

    # OMIE comes back: HA's scheduled retry sets the entry up.
    with patch("custom_components.omie.coordinator.pyomie_spot", _omie_up):
        freezer.tick(timedelta(minutes=1))
        async_fire_time_changed(hass)
        await hass.async_block_till_done(wait_background_tasks=True)

    assert entry.state is ConfigEntryState.LOADED
    assert float(hass.states.get("sensor.omie_spot_price_pt").state) == 100.0
    assert float(hass.states.get("sensor.omie_spot_price_es").state) == 90.0
