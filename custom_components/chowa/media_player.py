from __future__ import annotations

from homeassistant.components.media_player import (
    MediaPlayerEntity,
    MediaPlayerEntityFeature,
    MediaPlayerState,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .entity import ChowaEntity


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator = hass.data["chowa"][entry.entry_id]
    async_add_entities([ChowaMediaPlayer(coordinator)])


class ChowaMediaPlayer(ChowaEntity, MediaPlayerEntity):
    _attr_name = "Audio"
    _attr_icon = "mdi:volume-high"
    _attr_supported_features = (
        MediaPlayerEntityFeature.VOLUME_SET | MediaPlayerEntityFeature.VOLUME_MUTE
    )

    def __init__(self, coordinator):
        super().__init__(coordinator, "media_player")

    @property
    def state(self):
        data = self.coordinator.data or {}
        if data.get("state") != "device":
            return MediaPlayerState.OFF
        return MediaPlayerState.ON

    @property
    def volume_level(self):
        level = ((self.coordinator.data or {}).get("volume") or {}).get("level")
        return round(level / 100, 2) if level is not None else None

    @property
    def extra_state_attributes(self):
        data = self.coordinator.data or {}
        return {"app": data.get("app"), "window": data.get("window")}

    async def async_set_volume_level(self, volume: float) -> None:
        await self.coordinator.post("/api/volume", {"level": int(round(volume * 100))})

    async def async_mute_volume(self, mute: bool) -> None:
        await self.coordinator.post("/api/key", {"key": "mute"})
