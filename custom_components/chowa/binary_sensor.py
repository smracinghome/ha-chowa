from __future__ import annotations

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .entity import ChowaEntity


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator = hass.data["chowa"][entry.entry_id]
    async_add_entities([ChowaPowerBinarySensor(coordinator)])


class ChowaPowerBinarySensor(ChowaEntity, BinarySensorEntity):
    _attr_device_class = "power"
    _attr_name = "Encendido"

    def __init__(self, coordinator):
        super().__init__(coordinator, "power")

    @property
    def is_on(self):
        return (self.coordinator.data or {}).get("state") == "device"
