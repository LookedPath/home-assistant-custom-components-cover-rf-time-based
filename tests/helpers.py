"""Minimal config entry for testing setup and options."""

from homeassistant.config_entries import SOURCE_USER, ConfigEntry


class MockConfigEntry(ConfigEntry):
    """Supply defaults for a manually configured cover."""

    def __init__(self, *, domain, data, options=None, unique_id=None):
        super().__init__(
            domain=domain,
            data=data,
            options=options or {},
            unique_id=unique_id,
            title=data["name"],
            version=1,
            minor_version=1,
            discovery_keys={},
            source=SOURCE_USER,
            subentries_data=(),
        )

    def add_to_hass(self, hass):
        hass.config_entries._entries[self.entry_id] = self
