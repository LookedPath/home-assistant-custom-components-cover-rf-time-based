"""Use Core directly on stable and the matching pytest plugin on the minimum version."""

import pytest
from homeassistant import bootstrap, config_entries, core, loader
from homeassistant.const import __version__

if __version__ == "2025.7.0":

    @pytest.fixture(autouse=True)
    def enable_custom_components(enable_custom_integrations):
        """Enable custom integrations in the older plugin's test instance."""
        yield
else:

    @pytest.fixture
    async def hass(tmp_path):
        """Load real registries and restore state in an isolated configuration."""
        instance = core.HomeAssistant(str(tmp_path))
        loader.async_setup(instance)
        instance.config.skip_pip = True
        instance.config_entries = config_entries.ConfigEntries(instance, {})
        assert await bootstrap.async_load_base_functionality(instance)
        instance.state = core.CoreState.running
        try:
            yield instance
        finally:
            await instance.async_stop(force=True)
