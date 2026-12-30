"""Anonymized sample: per-tank dwell-time state machine.
Illustrates the event logic of the production system; client code,
model weights, thresholds and camera configuration are not included.
"""
from dataclasses import dataclass
from enum import Enum
import time


class TankState(Enum):
    EMPTY = "empty"
    ARRIVED = "arrived"
    DIPPING = "dipping"
    DEPARTED = "departed"


@dataclass
class TankMonitor:
    name: str
    standard_dwell_seconds: float
    state: TankState = TankState.EMPTY
    dip_in_at: float | None = None

    def on_beam_arrived(self) -> None:
        self.state = TankState.ARRIVED

    def on_dip_in(self, now: float | None = None) -> None:
        self.state = TankState.DIPPING
        self.dip_in_at = now if now is not None else time.monotonic()

    def on_dip_out(self, now: float | None = None) -> float | None:
        """Return dwell seconds and alert if over standard."""
        if self.dip_in_at is None:
            return None
        dwell = (now if now is not None else time.monotonic()) - self.dip_in_at
        self.state = TankState.DEPARTED
        self.dip_in_at = None
        if dwell > self.standard_dwell_seconds:
            self.alert(dwell)
        return dwell

    def alert(self, dwell: float) -> None:
        # Production version notified operators in near real time.
        print(f"[ALERT] {self.name}: dwell {dwell:.1f}s exceeds "
              f"standard {self.standard_dwell_seconds:.1f}s")
