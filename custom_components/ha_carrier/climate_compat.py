"""Run the native_* climate API on Home Assistant before 2026.11.

Home Assistant 2026.11 renamed the climate temperature properties to
``native_*`` (``native_temperature_unit``, ``native_current_temperature``,
``native_target_temperature[_high|_low]``). On 2026.11 and later this mixin is
empty. On older versions it provides the ``native_*`` properties and maps the
old names Home Assistant still reads onto them.

Put it before ``ClimateEntity`` in the bases of a climate entity.
"""

from __future__ import annotations

from homeassistant.components.climate import ClimateEntity

HAS_NATIVE_CLIMATE_API = hasattr(ClimateEntity, "native_temperature_unit")

if HAS_NATIVE_CLIMATE_API:

    class NativeClimateCompat:
        """Nothing to do: Home Assistant has the native_* climate API."""

else:

    class NativeClimateCompat:  # type: ignore[no-redef]
        """Provide the native_* climate API on Home Assistant before 2026.11."""

        _attr_native_temperature_unit: str
        _attr_native_current_temperature: float | None = None
        _attr_native_target_temperature: float | None = None
        _attr_native_target_temperature_high: float | None = None
        _attr_native_target_temperature_low: float | None = None

        @property
        def native_temperature_unit(self) -> str:
            """Return the unit the entity reports temperatures in."""
            return self._attr_native_temperature_unit

        @property
        def native_current_temperature(self) -> float | None:
            """Return the current temperature."""
            return self._attr_native_current_temperature

        @property
        def native_target_temperature(self) -> float | None:
            """Return the target temperature."""
            return self._attr_native_target_temperature

        @property
        def native_target_temperature_high(self) -> float | None:
            """Return the upper target temperature."""
            return self._attr_native_target_temperature_high

        @property
        def native_target_temperature_low(self) -> float | None:
            """Return the lower target temperature."""
            return self._attr_native_target_temperature_low

        @property
        def temperature_unit(self) -> str:
            """Old name Home Assistant reads before 2026.11."""
            return self.native_temperature_unit

        @property
        def current_temperature(self) -> float | None:
            """Old name Home Assistant reads before 2026.11."""
            return self.native_current_temperature

        @property
        def target_temperature(self) -> float | None:
            """Old name Home Assistant reads before 2026.11."""
            return self.native_target_temperature

        @property
        def target_temperature_high(self) -> float | None:
            """Old name Home Assistant reads before 2026.11."""
            return self.native_target_temperature_high

        @property
        def target_temperature_low(self) -> float | None:
            """Old name Home Assistant reads before 2026.11."""
            return self.native_target_temperature_low
