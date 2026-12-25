"""Map PX4 HIL_ACTUATOR_CONTROLS onto Unity ``cmd_controls``.

Custom airframe 22010 copies the SIH airplane mixer:
PWM_MAIN_FUNC1 201 aileron, 202 elevator, 203 rudder, 101 motor.
HIL_ACTUATOR_CONTROLS follows those output channels, 0-based.
"""

from __future__ import annotations

from dataclasses import dataclass


def _clamp(value: float, lo: float, hi: float) -> float:
    if value < lo:
        return lo
    if value > hi:
        return hi
    return value


@dataclass(frozen=True)
class UnityControls:
    aileron: float
    elevator: float
    rudder: float
    throttle: float

    def as_list(self) -> list[float]:
        return [self.aileron, self.elevator, self.rudder, self.throttle]


# Channel order after the 22010 mixer. Signs stay +1 until a live flight
# can check Unity surface sense. VTOL thrust and flaps are unused.
# 4003 SIM_GZ_SV_FUNC* and FW_SPOILERS_LND do not apply to this plant.
FLAP_CHANNELS_DROPPED = True
MIN_ACTUATOR_HZ = 50.0
AILERON_INDEX = 0
ELEVATOR_INDEX = 1
RUDDER_INDEX = 2
THROTTLE_INDEX = 3

# Default signs. First live flight must confirm Unity positive sense.
AILERON_SIGN = 1.0
ELEVATOR_SIGN = 1.0
RUDDER_SIGN = 1.0


def hil_controls_to_unity(controls: list[float] | tuple[float, ...]) -> UnityControls:
    """Convert one HIL_ACTUATOR_CONTROLS sample to Unity manual surfaces."""
    padded = list(controls) + [0.0] * 16
    aileron = _clamp(AILERON_SIGN * float(padded[AILERON_INDEX]), -1.0, 1.0)
    elevator = _clamp(ELEVATOR_SIGN * float(padded[ELEVATOR_INDEX]), -1.0, 1.0)
    rudder = _clamp(RUDDER_SIGN * float(padded[RUDDER_INDEX]), -1.0, 1.0)
    throttle_raw = float(padded[THROTTLE_INDEX])
    # PX4 HIL motor outputs are typically [0, 1]. Some stacks send [-1, 1].
    if throttle_raw < 0.0:
        throttle = _clamp((throttle_raw + 1.0) * 0.5, 0.0, 1.0)
    else:
        throttle = _clamp(throttle_raw, 0.0, 1.0)
    return UnityControls(aileron, elevator, rudder, throttle)


def idle_controls() -> UnityControls:
    return UnityControls(0.0, 0.0, 0.0, 0.0)


class HoldLastCommand:
    """Keep the last Unity command when PX4 pauses or the HIL link goes quiet."""

    def __init__(self) -> None:
        self._last = idle_controls()
        self._have_px4 = False

    @property
    def last(self) -> UnityControls:
        return self._last

    def update_from_hil(self, controls: list[float] | tuple[float, ...] | None) -> UnityControls:
        if controls is None:
            return self._last
        self._last = hil_controls_to_unity(controls)
        self._have_px4 = True
        return self._last

    def on_px4_pause(self) -> UnityControls:
        return self._last
