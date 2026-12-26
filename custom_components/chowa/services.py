from __future__ import annotations

import voluptuous as vol

from homeassistant.core import HomeAssistant, ServiceCall

from .const import DOMAIN


def _coordinators(hass: HomeAssistant):
    return list(hass.data.get(DOMAIN, {}).values())


def async_setup_services(hass: HomeAssistant) -> None:
    async def _send_text(call: ServiceCall) -> None:
        for coordinator in _coordinators(hass):
            await coordinator.post("/api/text", {"text": call.data["text"]})

    async def _send_key(call: ServiceCall) -> None:
        for coordinator in _coordinators(hass):
            await coordinator.post("/api/key", {"key": call.data["key"]})

    async def _open_screen(call: ServiceCall) -> None:
        for coordinator in _coordinators(hass):
            await coordinator.post("/api/open", {"screen": call.data["screen"]})

    async def _launch_app(call: ServiceCall) -> None:
        for coordinator in _coordinators(hass):
            await coordinator.post("/api/launch", {"component": call.data["component"]})

    hass.services.async_register(
        DOMAIN, "send_text", _send_text, schema=vol.Schema({vol.Required("text"): str})
    )
    hass.services.async_register(
        DOMAIN, "send_key", _send_key, schema=vol.Schema({vol.Required("key"): str})
    )
    hass.services.async_register(
        DOMAIN, "open_screen", _open_screen, schema=vol.Schema({vol.Required("screen"): str})
    )
    hass.services.async_register(
        DOMAIN, "launch_app", _launch_app, schema=vol.Schema({vol.Required("component"): str})
    )
