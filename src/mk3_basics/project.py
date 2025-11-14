"""
Project - The top-level container in Maschine
A Project contains Groups, Patterns, and Scenes
"""

from typing import List
from .group import Group
from .scene import Scene


class Project:
    """
    Represents a Maschine Project.

    A Project is the top-level container that holds everything:
    - Up to 8 Groups (A-H)
    - Up to 64 Scenes (pattern arrangements)
    - Global settings (tempo, swing, etc.)

    Think of a Project as a complete song or production session.
    """

    def __init__(self, name: str = "Untitled Project", tempo: float = 120.0):
        self.name = name
        self.tempo = tempo
        self.swing = 0  # 0-100%
        self.groups: List[Group] = []
        self.scenes: List[Scene] = []
        self.current_group_index = 0
        self.current_scene_index = 0

        # Initialize with empty groups (A-H)
        for i, letter in enumerate(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']):
            self.groups.append(Group(name=f"Group {letter}", index=i))

    def get_current_group(self) -> Group:
        """Get the currently selected group"""
        return self.groups[self.current_group_index]

    def select_group(self, index: int) -> Group:
        """Select a group by index (0-7)"""
        if 0 <= index < 8:
            self.current_group_index = index
            return self.groups[index]
        raise ValueError(f"Group index must be 0-7, got {index}")

    def add_scene(self, scene: Scene) -> None:
        """Add a new scene to the project"""
        if len(self.scenes) < 64:
            self.scenes.append(scene)
        else:
            raise ValueError("Maximum 64 scenes per project")

    def get_info(self) -> dict:
        """Get project information"""
        return {
            "name": self.name,
            "tempo": self.tempo,
            "swing": self.swing,
            "groups": len(self.groups),
            "scenes": len(self.scenes),
            "current_group": self.groups[self.current_group_index].name
        }

    def __str__(self) -> str:
        return f"Project: {self.name} ({self.tempo} BPM) - {len(self.groups)} Groups, {len(self.scenes)} Scenes"
