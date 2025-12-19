"""Binary sensor platform for Bart Realtime."""

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.const import EntityCategory

from . import BrotherQLSimpleConfigEntry
from .entity import BrotherQLSimpleEntity


async def async_setup_entry(hass, entry: BrotherQLSimpleConfigEntry, async_add_devices):
    """Setup binary_sensor platform."""
    trains_coordinator = entry.runtime_data.trains_coordinator
    async_add_devices([BrotherQLSimpleAPIConnectedBinarySensor(trains_coordinator, entry)])
    announcements_coordinator = entry.runtime_data.announcements_coordinator
    async_add_devices(
        [
            BrotherQLSimpleAPIConnectedBinarySensor(announcements_coordinator, entry),
        ]
    )


class BrotherQLSimpleAPIConnectedBinarySensor(BrotherQLSimpleEntity, BinarySensorEntity):
    """brother_ql_simple binary_sensor class."""

    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY

    @property
    def name(self):
        """Return the name of the sensor."""
        return f"Bart {self.coordinator_type} API Connected"

    @property
    def unique_id_suffix(self):
        return "api_connected"

    @property
    def is_on(self):
        """Return true if the binary_sensor is on."""
        return self.coordinator.get_is_connected()
