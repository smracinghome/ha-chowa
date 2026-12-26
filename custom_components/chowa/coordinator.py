from __future__ import annotations

import logging
from datetime import timedelta

import aiohttp

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, SCAN_INTERVAL

_LOGGER = logging.getLogger(__name__)


class ChowaCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, host: str, port: int) -> None:
        self.host = host
        self.port = port
        self.base_url = f"http://{host}:{port}"
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=SCAN_INTERVAL),
        )

    @property
    def session(self):
        return async_get_clientsession(self.hass)

    async def _async_update_data(self):
        try:
            async with self.session.get(
                f"{self.base_url}/api/status",
                timeout=aiohttp.ClientTimeout(total=3),
            ) as resp:
                resp.raise_for_status()
                return await resp.json(content_type=None)
        except Exception as err:  # noqa: BLE001
            raise UpdateFailed(str(err)) from err

    async def post(self, path: str, payload: dict):
        async with self.session.post(
            f"{self.base_url}{path}",
            json=payload,
            timeout=aiohttp.ClientTimeout(total=6),
        ) as resp:
            resp.raise_for_status()
            try:
                return await resp.json(content_type=None)
            except Exception:  # noqa: BLE001
                return {}
