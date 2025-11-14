"""
Pattern - A MIDI sequence in Maschine
Patterns contain note/event data for sounds
"""

from typing import List, Tuple


class Pattern:
    """
    Represents a Maschine Pattern.

    A Pattern is a MIDI sequence that contains:
    - Note events (which pad, when, how hard)
    - Automation data
    - Length (in bars)

    Each Group can have multiple Patterns.
    Think of Patterns as:
    - A drum beat
    - A bass line
    - A melody sequence

    Patterns are arranged in Scenes to create full arrangements.
    """

    def __init__(self, name: str = "Pattern 1", length_bars: int = 1):
        self.name = name
        self.length_bars = length_bars  # Pattern length in bars
        self.length_beats = length_bars * 4  # Assuming 4/4 time
        self.events: List[Tuple] = []  # List of (time, pad_index, velocity, duration)
        self.color = "blue"

    def add_note(self, time: float, pad_index: int, velocity: float = 0.8, duration: float = 0.1) -> None:
        """
        Add a note event to the pattern.

        Args:
            time: When to play (in beats, 0.0 to length_beats)
            pad_index: Which pad to trigger (0-15)
            velocity: How hard to hit (0.0 to 1.0)
            duration: How long to hold (in beats)
        """
        if 0 <= time < self.length_beats and 0 <= pad_index < 16:
            event = (time, pad_index, velocity, duration)
            self.events.append(event)
            # Keep events sorted by time
            self.events.sort(key=lambda x: x[0])
        else:
            raise ValueError(f"Invalid note parameters: time={time}, pad={pad_index}")

    def remove_note(self, time: float, pad_index: int) -> None:
        """Remove a note event from the pattern"""
        self.events = [e for e in self.events if not (e[0] == time and e[1] == pad_index)]

    def clear(self) -> None:
        """Clear all events from the pattern"""
        self.events = []

    def get_events_at_time(self, time: float, tolerance: float = 0.01) -> List[Tuple]:
        """Get all events at a specific time (with tolerance)"""
        return [e for e in self.events if abs(e[0] - time) < tolerance]

    def get_events_for_pad(self, pad_index: int) -> List[Tuple]:
        """Get all events for a specific pad"""
        return [e for e in self.events if e[1] == pad_index]

    def quantize(self, grid: float = 0.25) -> None:
        """
        Quantize all events to a grid (e.g., 0.25 = 16th notes).

        Args:
            grid: Grid resolution in beats (0.25 = 16th, 0.5 = 8th, 1.0 = quarter)
        """
        quantized_events = []
        for time, pad, vel, dur in self.events:
            quantized_time = round(time / grid) * grid
            quantized_events.append((quantized_time, pad, vel, dur))
        self.events = quantized_events

    def get_info(self) -> dict:
        """Get pattern information"""
        return {
            "name": self.name,
            "length": f"{self.length_bars} bars ({self.length_beats} beats)",
            "events": len(self.events),
            "color": self.color
        }

    @staticmethod
    def create_basic_beat() -> 'Pattern':
        """Factory method to create a basic 4/4 beat pattern"""
        pattern = Pattern(name="Basic Beat", length_bars=1)

        # Kick on 1 and 3
        pattern.add_note(0.0, 0, 0.9, 0.1)  # Pad 1 (kick) on beat 1
        pattern.add_note(2.0, 0, 0.9, 0.1)  # Pad 1 (kick) on beat 3

        # Snare on 2 and 4
        pattern.add_note(1.0, 1, 0.85, 0.1)  # Pad 2 (snare) on beat 2
        pattern.add_note(3.0, 1, 0.85, 0.1)  # Pad 2 (snare) on beat 4

        # Hi-hats on every 8th note
        for i in range(8):
            velocity = 0.7 if i % 2 == 0 else 0.5  # Accent on downbeats
            pattern.add_note(i * 0.5, 2, velocity, 0.1)  # Pad 3 (hihat)

        return pattern

    def __str__(self) -> str:
        return f"Pattern: {self.name} ({self.length_bars} bars, {len(self.events)} events)"
