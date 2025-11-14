"""
Scene - A snapshot of pattern assignments in Maschine
Scenes allow you to arrange patterns into a song structure
"""

from typing import Dict, Optional


class Scene:
    """
    Represents a Maschine Scene.

    A Scene is a snapshot that defines which Pattern plays in which Group:
    - Group A plays Pattern 2
    - Group B plays Pattern 1
    - Group C is empty (silent)
    - etc.

    Scenes are arranged vertically and triggered in sequence to create
    a full song arrangement (Intro, Verse, Chorus, Bridge, etc.).

    Think of Scenes as rows in an arrangement:
    - Scene 1: Intro (just drums)
    - Scene 2: Verse (drums + bass)
    - Scene 3: Chorus (drums + bass + synth)
    """

    def __init__(self, name: str = "Scene 1", index: int = 0):
        self.name = name
        self.index = index  # 0-63
        self.pattern_assignments: Dict[int, Optional[int]] = {}  # {group_index: pattern_index}
        self.color = "purple"
        self.length_bars = 4  # Default scene length

        # Initialize empty assignments for 8 groups
        for i in range(8):
            self.pattern_assignments[i] = None

    def assign_pattern(self, group_index: int, pattern_index: int) -> None:
        """
        Assign a pattern to a group in this scene.

        Args:
            group_index: Which group (0-7 for A-H)
            pattern_index: Which pattern to play
        """
        if 0 <= group_index < 8:
            self.pattern_assignments[group_index] = pattern_index
        else:
            raise ValueError(f"Group index must be 0-7, got {group_index}")

    def clear_pattern(self, group_index: int) -> None:
        """Remove pattern assignment from a group"""
        if 0 <= group_index < 8:
            self.pattern_assignments[group_index] = None

    def get_pattern_for_group(self, group_index: int) -> Optional[int]:
        """Get the pattern assigned to a group"""
        return self.pattern_assignments.get(group_index)

    def get_active_groups(self) -> list:
        """Get list of groups that have patterns assigned"""
        return [i for i, p in self.pattern_assignments.items() if p is not None]

    def duplicate(self, new_name: str = None, new_index: int = None) -> 'Scene':
        """Create a duplicate of this scene"""
        new_scene = Scene(
            name=new_name or f"{self.name} (Copy)",
            index=new_index or self.index + 1
        )
        new_scene.pattern_assignments = self.pattern_assignments.copy()
        new_scene.color = self.color
        new_scene.length_bars = self.length_bars
        return new_scene

    def get_info(self) -> dict:
        """Get scene information"""
        active_groups = len(self.get_active_groups())
        return {
            "name": self.name,
            "index": self.index,
            "active_groups": f"{active_groups}/8",
            "length": f"{self.length_bars} bars",
            "color": self.color
        }

    def __str__(self) -> str:
        active = len(self.get_active_groups())
        return f"Scene {self.index + 1}: {self.name} ({active}/8 groups active)"
