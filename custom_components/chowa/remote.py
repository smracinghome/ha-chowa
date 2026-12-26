from __future__ import annotations

from homeassistant.components.remote import RemoteEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .entity import ChowaEntity

FOCUS_UP = ("focus_up", "focus_front")
FOCUS_DOWN = ("focus_down", "focus_back")


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator = hass.data["chowa"][entry.entry_id]
    async_add_entities([ChowaRemote(coordinator)])


class ChowaRemote(ChowaEntity, RemoteEntity):
    _attr_name = "Control remoto"
    _attr_icon = "mdi:remote"

    def __init__(self, coordinator):
        super().__init__(coordinator, "remote")
        self._attr_is_on = True

    async def async_send_command(self, command, **kwargs) -> None:
        for raw in command:
            cmd = str(raw).strip().lower()
            if cmd in FOCUS_UP:
                await self.coordinator.post("/api/focus", {"direction": "front"})
            elif cmd in FOCUS_DOWN:
                await self.coordinator.post("/api/focus", {"direction": "back"})
            else:
                await self.coordinator.post("/api/key", {"key": cmd})
