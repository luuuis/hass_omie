from __future__ import annotations

import logging
from typing import NamedTuple

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from ._vendor.pyomie.model import OMIEResults

_LOGGER = logging.getLogger(__name__)

OMIEFile = dict[str, float | list[float]]
"""A dict parsed from one of the OMIE CSV file."""


class OMIESources[DataT](NamedTuple):
    """Pair of coordinators that source OMIE market results for today and tomorrow."""

    today: DataUpdateCoordinator[OMIEResults[DataT]]
    """Today's market results (CET)."""

    tomorrow: DataUpdateCoordinator[OMIEResults[DataT]]
    """Tomorrow's market results (CET)."""

    yesterday: DataUpdateCoordinator[OMIEResults[DataT]]
    """Yesterday's market results (CET)."""


class OMIECoordinators(NamedTuple):
    spot: OMIESources
    """Spot prices."""
