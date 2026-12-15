from __future__ import annotations

import logging
import statistics
from datetime import date, datetime, timedelta, tzinfo

import pytz
from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CURRENCY_EURO, EVENT_CORE_CONFIG_UPDATE, UnitOfEnergy
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceEntryType
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util import slugify, utcnow

from . import OMIECoordinators
from ._vendor.pyomie.model import OMIEResults, SpotData
from ._vendor.pyomie.util import localize_quarter_hourly_data
from .const import CET, DOMAIN
from .model import OMIESources
from .translations import DEVICE_NAMES, ENTITY_NAMES

_LOGGER = logging.getLogger(__name__)

_TZ_LISBON = pytz.timezone("Europe/Lisbon")
_TZ_MADRID = pytz.timezone("Europe/Madrid")


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> bool:
    """Set up OMIE from its config entry."""
    coordinators: OMIECoordinators = hass.data[DOMAIN]

    device_names = DEVICE_NAMES.get_all(hass.config.language)
    device_info = DeviceInfo(
        configuration_url=f"https://www.omie.es/{DEVICE_NAMES.lang(hass.config.language)}/market-results",
        entry_type=DeviceEntryType.SERVICE,
        identifiers={(DOMAIN, entry.entry_id)},
        manufacturer=device_names.device_manufacturer,
        name=device_names.device_name,
        model=device_names.device_model,
    )

    entity_names = ENTITY_NAMES.get_all(hass.config.language)

    class PriceEntity(SensorEntity):
        def __init__(
            self, sources: OMIESources[SpotData], key: str, series: str, tz: tzinfo
        ):
            """Initialize the sensor."""
            self._attr_device_info = device_info
            self._attr_native_unit_of_measurement = (
                f"{CURRENCY_EURO}/{UnitOfEnergy.MEGA_WATT_HOUR}"
            )
            self._attr_state_class = SensorStateClass.MEASUREMENT
            self._attr_unique_id = slugify(f"omie_{key}")
            self._attr_name = getattr(entity_names, f"{key}")
            self._attr_icon = "mdi:currency-eur"
            self._attr_should_poll = False
            self._key = key
            self._series = series
            self._sources = sources
            self._tz = tz
            self._local_tz = None
            self.entity_id = f"sensor.{self._attr_unique_id}"

        async def async_added_to_hass(self) -> None:
            """Register callbacks."""
            self._local_tz = await self.hass.async_add_executor_job(
                pytz.timezone, self.hass.config.time_zone
            )

            @callback
            def update(write_state: bool = True) -> None:
                """Update this sensor's state."""
                today_data = self._sources.today.data
                tomorrow_data = self._sources.tomorrow.data
                yesterday_data = self._sources.yesterday.data

                if None in [today_data, yesterday_data]:
                    # not all necessary data available yet
                    self._attr_native_value = None
                    self._attr_extra_state_attributes = None
                    return

                cet_today_hourly_data = _localize_quarter_hourly_data(
                    today_data, self._series
                )
                cet_tomorrow_hourly_data = _localize_quarter_hourly_data(
                    tomorrow_data, self._series
                )
                cet_yesterday_hourly_data = _localize_quarter_hourly_data(
                    yesterday_data, self._series
                )
                cet_hourly_data = (
                    cet_yesterday_hourly_data
                    | cet_today_hourly_data
                    | cet_tomorrow_hourly_data
                )

                now = utcnow().astimezone(self._local_tz)
                today = now.date()
                tomorrow = today + timedelta(days=1)

                local_today_hourly_data = {
                    h: cet_hourly_data.get(h.astimezone(CET))
                    for h in _day_quarter_hours(today, self._local_tz)
                }
                local_tomorrow_hourly_data = {
                    h: cet_hourly_data.get(h.astimezone(CET))
                    for h in _day_quarter_hours(tomorrow, self._local_tz)
                }
                local_start_of_quarter_hour = self._local_tz.normalize(
                    now.replace(minute=now.minute // 15 * 15, second=0, microsecond=0)
                )

                self._attr_native_value = local_today_hourly_data.get(
                    local_start_of_quarter_hour
                )
                self._attr_extra_state_attributes = {
                    "OMIE_today_average": _day_average(cet_today_hourly_data),
                    "today_provisional": None in local_today_hourly_data.values(),
                    "today_average": _day_average(local_today_hourly_data),
                    "today_hours": local_today_hourly_data,
                    "OMIE_tomorrow_average": _day_average(cet_tomorrow_hourly_data),
                    "tomorrow_provisional": len(local_tomorrow_hourly_data) == 0
                    or None in local_tomorrow_hourly_data.values(),
                    "tomorrow_average": _day_average(local_tomorrow_hourly_data),
                    "tomorrow_hours": local_tomorrow_hourly_data
                    if len(local_tomorrow_hourly_data) > 0
                    else None,
                }

                if write_state:
                    self.async_schedule_update_ha_state()

            async def handle_core_config_update(event) -> None:
                if "time_zone" in event.data:
                    self._local_tz = await self.hass.async_add_executor_job(
                        pytz.timezone, self.hass.config.time_zone
                    )
                    update()

            self.async_on_remove(
                self.hass.bus.async_listen(
                    EVENT_CORE_CONFIG_UPDATE, handle_core_config_update
                )
            )
            self.async_on_remove(self._sources.today.async_add_listener(update))
            self.async_on_remove(self._sources.tomorrow.async_add_listener(update))
            self.async_on_remove(self._sources.yesterday.async_add_listener(update))

            # the coordinators already hold data from their first refresh, so set
            # the initial state now; HA writes it once this method returns.
            update(write_state=False)

    sensors = [
        PriceEntity(
            sources=coordinators.spot,
            key="spot_price_pt",
            series="pt_spot_price",
            tz=_TZ_LISBON,
        ),
        PriceEntity(
            sources=coordinators.spot,
            key="spot_price_es",
            series="es_spot_price",
            tz=_TZ_MADRID,
        ),
    ]

    async_add_entities(sensors, update_before_add=True)

    return True


def _localize_quarter_hourly_data(
    results: OMIEResults[SpotData], series_name: str
) -> dict[datetime, float]:
    """Localize incoming quarter-hourly data to the CET timezone."""
    if results is None:
        return {}

    market_date = results.market_date
    quarter_hourly_data: list[float] = getattr(results.contents, series_name)

    return {
        datetime.fromisoformat(date_str): value
        for date_str, value in localize_quarter_hourly_data(
            market_date, quarter_hourly_data
        ).items()
    }


def _day_quarter_hours(day: date, tz) -> list[datetime]:
    """Returns a list of every hour in the given date, normalized to the given time zone."""
    zero = tz.localize(datetime(day.year, day.month, day.day))
    quarter = [
        tz.normalize(zero + timedelta(hours=m // 4, minutes=(m % 4) * 15))
        for m in range(25 * 4)
    ]
    return [
        qh for qh in quarter if qh.date() == day
    ]  # >96th quarter-hour only occurs once a year


def _day_average(hours_in_day: dict[datetime, float]) -> float | None:
    """Returns the arithmetic mean of the day's prices if possible."""
    values = (
        []
        if hours_in_day is None
        else list(filter(lambda elem: elem is not None, hours_in_day.values()))
    )
    if len(values) == 0:
        return None
    else:
        return round(statistics.mean(values), 2)
