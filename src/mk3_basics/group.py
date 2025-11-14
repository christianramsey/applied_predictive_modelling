"""
Group - A container for Sounds in Maschine
Groups are like instrument tracks or drum kits
"""

from typing import List


class Group:
    """
    Represents a Maschine Group.

    A Group contains up to 16 Sounds (mapped to pads 1-16).
    Think of a Group as:
    - A drum kit (kick, snare, hats, etc. on different pads)
    - An instrument section (bass, leads, pads, etc.)
    - A track in your arrangement

    The MK3 has 8 Groups (A-H), accessible via Group buttons.
    """

    def __init__(self, name: str = "Untitled Group", index: int = 0):
        self.name = name
        self.index = index  # 0-7 (A-H)
        self.sounds: List = []  # List of Sound objects
        self.color = self._get_default_color(index)
        self.volume = 0.8  # 0.0 to 1.0
        self.pan = 0.0  # -1.0 (left) to 1.0 (right)
        self.mute = False
        self.solo = False

        # Initialize 16 empty sound slots
        for i in range(16):
            self.sounds.append(None)

    def _get_default_color(self, index: int) -> str:
        """Get default color for group based on index"""
        colors = ['red', 'orange', 'yellow', 'green', 'cyan', 'blue', 'purple', 'pink']
        return colors[index % 8]

    def add_sound(self, sound, pad_index: int) -> None:
        """Add a sound to a specific pad (0-15)"""
        if 0 <= pad_index < 16:
            self.sounds[pad_index] = sound
            sound.pad_index = pad_index
        else:
            raise ValueError(f"Pad index must be 0-15, got {pad_index}")

    def get_sound(self, pad_index: int):
        """Get the sound assigned to a pad"""
        if 0 <= pad_index < 16:
            return self.sounds[pad_index]
        return None

    def remove_sound(self, pad_index: int) -> None:
        """Remove a sound from a pad"""
        if 0 <= pad_index < 16:
            self.sounds[pad_index] = None

    def get_active_sounds(self) -> List:
        """Get all non-empty sound slots"""
        return [s for s in self.sounds if s is not None]

    def get_info(self) -> dict:
        """Get group information"""
        active_sounds = len(self.get_active_sounds())
        return {
            "name": self.name,
            "index": self.index,
            "color": self.color,
            "sounds": f"{active_sounds}/16",
            "volume": f"{int(self.volume * 100)}%",
            "mute": self.mute,
            "solo": self.solo
        }

    def __str__(self) -> str:
        active = len(self.get_active_sounds())
        return f"Group {chr(65 + self.index)}: {self.name} ({active}/16 sounds)"
