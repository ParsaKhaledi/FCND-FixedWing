"""Main loop: Unity state -> PX4 HIL, PX4 actuators -> Unity manual surfaces."""

from __future__ import annotations

import argparse
import signal
import sys
import threading
import time

from sim_bridge.actuators import MIN_ACTUATOR_HZ, HoldLastCommand
from sim_bridge.capability import blocked_report, current_player_capability
from sim_bridge.clock import MonotonicClock, serve_clock
from sim_bridge.config import BridgeConfig
from sim_bridge.control_owner import BRIDGE_CONTROLLER, STUDENT_CONTROLLER
from sim_bridge.px4_link import Px4HilLink
from sim_bridge.reset import ResetHook, serve_reset
from sim_bridge.sensors import synthesize_hil_gps, synthesize_hil_sensor
from sim_bridge.unity_link import UnityLink


class SimBridge:
    def __init__(self, config: BridgeConfig | None = None) -> None:
        self.config = config or BridgeConfig.from_env()
        self.clock = MonotonicClock()
        self.px4 = Px4HilLink(self.config.px4_hil_host, self.config.px4_hil_port)
        self.unity = UnityLink(
            self.config.unity_host,
            self.config.unity_port,
            timeout_s=self.config.unity_connect_timeout_s,
        )
        self.reset = ResetHook(self.config)
        self._stop = threading.Event()
        self._held = HoldLastCommand()
        if self.config.actuator_hz < MIN_ACTUATOR_HZ:
            raise ValueError(f"actuator_hz must be >= {MIN_ACTUATOR_HZ}")
        if self.config.speed_factor != 1.0:
            raise ValueError("Unity bridge runs at speed factor 1")

    def run(self, connect_unity: bool = True) -> int:
        cap = current_player_capability()
        print(blocked_report(), flush=True)
        print(
            f"control_owner={BRIDGE_CONTROLLER} student={STUDENT_CONTROLLER} unused",
            flush=True,
        )
        print(
            f"sim_bridge listening for PX4 HIL on "
            f"{self.config.px4_hil_host}:{self.config.px4_hil_port}",
            flush=True,
        )
        reset_thread = threading.Thread(
            target=serve_reset,
            args=(self.reset, self.config.reset_host, self.config.reset_port, self._stop),
            daemon=True,
        )
        reset_thread.start()
        clock_thread = threading.Thread(
            target=serve_clock,
            args=(self.clock, self.config.clock_host, self.config.clock_port, self._stop),
            daemon=True,
        )
        clock_thread.start()
        self.px4.listen()

        if connect_unity:
            self._connect_unity_with_retry()

        sensor_period = 1.0 / self.config.hil_sensor_hz
        gps_period = 1.0 / self.config.hil_gps_hz
        actuator_period = 1.0 / self.config.actuator_hz
        next_sensor = time.monotonic()
        next_gps = time.monotonic()
        next_actuator = time.monotonic()
        next_heartbeat = time.monotonic()

        while not self._stop.is_set():
            now = time.monotonic()
            if connect_unity:
                try:
                    self.unity.poll()
                except Exception as exc:
                    print(f"unity poll failed: {exc}", flush=True)
                    self.unity.close()
                    self._connect_unity_with_retry()

            controls = self.px4.poll_actuators()
            if controls is None:
                held = self._held.on_px4_pause()
            else:
                held = self._held.update_from_hil(controls)

            # HIL stamps come from the bridge clock, never Unity boot time.
            stamp = self.clock.now_usec()
            if now >= next_heartbeat:
                self.px4.send_heartbeat()
                next_heartbeat = now + 1.0
            if now >= next_sensor:
                sample = synthesize_hil_sensor(self.unity.state, stamp)
                self.px4.send_hil_sensor(sample)
                next_sensor = now + sensor_period
            if now >= next_gps:
                gps = synthesize_hil_gps(
                    self.unity.state,
                    stamp,
                    self.config.home_lat_deg,
                    self.config.home_lon_deg,
                    self.config.home_alt_m,
                )
                self.px4.send_hil_gps(gps)
                next_gps = now + gps_period
            if now >= next_actuator and self.unity.connected:
                self.unity.send_controls(held, stamp)
                next_actuator = now + actuator_period

            time.sleep(0.001)

        self.unity.close()
        self.px4.close()
        # Live pad flight is not claimed. Capability stays blocked.
        return 0 if not cap.live_flight_allowed else 0

    def stop(self) -> None:
        self._stop.set()

    def _connect_unity_with_retry(self) -> None:
        while not self._stop.is_set():
            try:
                print(
                    f"connecting Unity tcp:{self.config.unity_host}:{self.config.unity_port} "
                    "(README: Run Python code first)",
                    flush=True,
                )
                self.unity.connect()
                self.unity.set_manual_mode()
                self.unity.arm()
                print("Unity HEARTBEAT received; SUB_MODE_MANUAL requested", flush=True)
                return
            except Exception as exc:
                print(f"Unity connect waiting: {exc}", flush=True)
                self.unity.close()
                self._stop.wait(2.0)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--no-unity",
        action="store_true",
        help="Do not connect to Unity. Used by unit tests and dry bring-up.",
    )
    parser.add_argument(
        "--probe-capability",
        action="store_true",
        help="Print the current player capability report and exit.",
    )
    args = parser.parse_args(argv)
    if args.probe_capability:
        print(blocked_report())
        return 2
    bridge = SimBridge()

    def _stop(_signum: int, _frame: object) -> None:
        bridge.stop()

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)
    return bridge.run(connect_unity=not args.no_unity)


if __name__ == "__main__":
    sys.exit(main())
