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

        ports = list(self._topology.items())

        for p_index, (usb_port, device) in enumerate(ports):

            is_last_port = p_index == len(ports) - 1
            port_branch = "└─" if is_last_port else "├─"

            lines.append(f" {port_branch} {usb_port}")

            if "hub" in device:

                hub = device["hub"]

                pipe = "    " if is_last_port else " │   "
                lines.append(f"{pipe}└─ {hub['name']}")

                drives = hub["drives"]

                for d_index, drive in enumerate(drives):

                    is_last_drive = d_index == len(drives) - 1
                    drive_branch = "└─" if is_last_drive else "├─"

                    lines.append(f"{pipe}    {drive_branch} {drive}")

            elif "drive" in device:

                pipe = "    " if is_last_port else " │   "
                lines.append(f"{pipe}└─ {device['drive']}")

        return "\n".join(lines)