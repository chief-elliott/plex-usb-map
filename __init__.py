from homeassistant.core import HomeAssistant
from homeassistant.helpers.discovery import async_load_platform
from .const import DOMAIN


async def async_setup(hass: HomeAssistant, config):

    if DOMAIN not in config:
        return True

    hass.data[DOMAIN] = config[DOMAIN]

    hass.async_create_task(
        async_load_platform(
            hass,
            "sensor",
            DOMAIN,
            {},
            config,
        )
    )

    return True