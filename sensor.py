from homeassistant.components.sensor import SensorEntity
from .const import DOMAIN


def setup_platform(hass, config, add_entities, discovery_info=None):

    topology = hass.data[DOMAIN]["topology"]

    add_entities([PlexUSBMapSensor(topology)])


class PlexUSBMapSensor(SensorEntity):

    def __init__(self, topology):
        self._topology = topology
        self._attr_name = "Plex USB Map"
        self._attr_unique_id = "plex_usb_map"

    @property
    def native_value(self):

        lines = ["Plex Server"]

        for usb_port, device in self._topology.items():

            lines.append(f" ├─ {usb_port}")

            if "hub" in device:
                hub = device["hub"]
                lines.append(f" │   └─ {hub['name']}")

                for drive in hub["drives"]:
                    lines.append(f" │       ├─ {drive}")

            elif "drive" in device:
                lines.append(f" │   └─ {device['drive']}")

        return "\n".join(lines)