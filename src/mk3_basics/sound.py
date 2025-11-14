"""
Sound - An individual instrument or sample in Maschine
Sounds are the basic building blocks mapped to pads
"""


class Sound:
    """
    Represents a Maschine Sound.

    A Sound is an individual instrument or sample:
    - Assigned to one of 16 pads in a Group
    - Can be a drum hit, synth note, or sample
    - Has its own volume, pitch, effects, etc.

    When you hit a pad on the MK3, you're triggering a Sound.
    """

    def __init__(self, name: str = "Untitled Sound", sound_type: str = "sample"):
        self.name = name
        self.sound_type = sound_type  # 'sample', 'synth', 'drum'
        self.pad_index = None  # Which pad (0-15) this sound is on
        self.color = "white"

        # Sound properties
        self.volume = 0.8  # 0.0 to 1.0
        self.pan = 0.0  # -1.0 (left) to 1.0 (right)
        self.pitch = 0  # Semitones -48 to +48
        self.mute = False
        self.solo = False

        # Sample-specific properties
        self.sample_path = None
        self.sample_start = 0.0
        self.sample_end = 1.0

        # Envelope
        self.attack = 0.01
        self.decay = 0.1
        self.sustain = 0.7
        self.release = 0.1

    def trigger(self, velocity: float = 0.8) -> dict:
        """
        Simulate triggering this sound (like hitting the pad)

        Args:
            velocity: How hard the pad was hit (0.0 to 1.0)

        Returns:
            dict: Information about the triggered sound
        """
        if self.mute:
            return {"triggered": False, "reason": "muted"}

        effective_volume = self.volume * velocity

        return {
            "triggered": True,
            "sound": self.name,
            "type": self.sound_type,
            "volume": effective_volume,
            "pitch": self.pitch,
            "pad": self.pad_index
        }

    def get_info(self) -> dict:
        """Get sound information"""
        return {
            "name": self.name,
            "type": self.sound_type,
            "pad": self.pad_index if self.pad_index is not None else "Not assigned",
            "volume": f"{int(self.volume * 100)}%",
            "pitch": f"{self.pitch:+d} st" if self.pitch != 0 else "0 st",
            "mute": self.mute,
            "solo": self.solo
        }

    @staticmethod
    def create_drum_sound(name: str, drum_type: str) -> 'Sound':
        """Factory method to create common drum sounds"""
        sound = Sound(name=name, sound_type="drum")

        # Set different envelopes based on drum type
        if drum_type == "kick":
            sound.attack = 0.001
            sound.decay = 0.3
            sound.sustain = 0.0
            sound.release = 0.1
            sound.color = "red"
        elif drum_type == "snare":
            sound.attack = 0.001
            sound.decay = 0.15
            sound.sustain = 0.0
            sound.release = 0.08
            sound.color = "yellow"
        elif drum_type == "hihat":
            sound.attack = 0.001
            sound.decay = 0.05
            sound.sustain = 0.0
            sound.release = 0.03
            sound.color = "cyan"
        elif drum_type == "clap":
            sound.attack = 0.001
            sound.decay = 0.1
            sound.sustain = 0.0
            sound.release = 0.05
            sound.color = "orange"

        return sound

    def __str__(self) -> str:
        pad_str = f"Pad {self.pad_index + 1}" if self.pad_index is not None else "Unassigned"
        return f"Sound: {self.name} ({self.sound_type}) - {pad_str}"
