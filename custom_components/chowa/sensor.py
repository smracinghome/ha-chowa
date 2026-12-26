from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .entity import ChowaEntity


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator = hass.data["chowa"][entry.entry_id]
    async_add_entities([ChowaAppSensor(coordinator), ChowaVolumeSensor(coordinator)])


class ChowaAppSensor(ChowaEntity, SensorEntity):
    _attr_icon = "mdi:application"

    def __init__(self, coordinator):
        super().__init__(coordinator, "app")
        self._attr_name = "App"

    @property
    def native_value(self):
        return (self.coordinator.data or {}).get("app")

    @property
    def extra_state_attributes(self):
        data = self.coordinator.data or {}
        return {"window": data.get("window"), "volume": (data.get("volume") or {}).get("level")}


class ChowaVolumeSensor(ChowaEntity, SensorEntity):
    _attr_icon = "mdi:volume-high"
    _attr_native_unit_of_measurement = "%"

    def __init__(self, coordinator):
        super().__init__(coordinator, "volume")
        self._attr_name = "Volumen"

    @property
    def native_value(self):
        return ((self.coordinator.data or {}).get("volume") or {}).get("level")
