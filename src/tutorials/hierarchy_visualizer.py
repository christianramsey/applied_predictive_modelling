"""
Hierarchy Visualizer - Interactive visual representation of MK3 object relationships
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mk3_basics import Project, Group, Sound, Pattern, Scene


class HierarchyVisualizer:
    """
    Interactive visualizer for exploring the Maschine MK3 object hierarchy.
    Allows users to navigate through Project → Group → Sound → Pattern → Event relationships.
    """

    def __init__(self):
        self.demo_project = self._create_demo_project()
        self.current_view = "project"
        self.selected_group = 0
        self.selected_sound = 0
        self.selected_pattern = 0

    def _create_demo_project(self) -> Project:
        """Create a demo project with sample data"""
        project = Project(name="Demo Song", tempo=128.0)

        # Create a drum group
        drums = project.groups[0]
        drums.name = "Drums"
        kick = Sound.create_drum_sound("Kick", "kick")
        snare = Sound.create_drum_sound("Snare", "snare")
        hihat = Sound.create_drum_sound("Hi-Hat", "hihat")
        drums.add_sound(kick, 0)
        drums.add_sound(snare, 1)
        drums.add_sound(hihat, 2)

        # Create a bass group
        bass = project.groups[1]
        bass.name = "Bass"
        bass.add_sound(Sound(name="Sub Bass", sound_type="synth"), 0)

        # Create a synth group
        synth = project.groups[2]
        synth.name = "Synth Lead"
        synth.add_sound(Sound(name="Saw Lead", sound_type="synth"), 0)

        # Add a basic pattern
        pattern = Pattern.create_basic_beat()

        # Add scenes
        intro = Scene(name="Intro", index=0)
        intro.assign_pattern(0, 0)

        verse = Scene(name="Verse", index=1)
        verse.assign_pattern(0, 0)
        verse.assign_pattern(1, 0)

        chorus = Scene(name="Chorus", index=2)
        chorus.assign_pattern(0, 0)
        chorus.assign_pattern(1, 0)
        chorus.assign_pattern(2, 0)

        project.add_scene(intro)
        project.add_scene(verse)
        project.add_scene(chorus)

        return project

    def start(self):
        """Start the interactive hierarchy visualizer"""
        print("\n" + "="*70)
        print("  MASCHINE MK3 HIERARCHY VISUALIZER")
        print("  Interactive Object Explorer")
        print("="*70 + "\n")

        self.show_main_menu()

    def show_main_menu(self):
        """Display the main menu"""
        while True:
            print("\n" + "="*70)
            print("HIERARCHY VISUALIZER - Main Menu")
            print("="*70)
            print("\n1. View Complete Hierarchy (Tree View)")
            print("2. Explore Project Level")
            print("3. Explore Group Level")
            print("4. Explore Sound Level")
            print("5. Explore Pattern Level")
            print("6. Explore Scene Level")
            print("7. View Object Relationships Diagram")
            print("8. Exit")

            choice = input("\nSelect option (1-8): ").strip()

            if choice == "1":
                self.view_complete_hierarchy()
            elif choice == "2":
                self.explore_project_level()
            elif choice == "3":
                self.explore_group_level()
            elif choice == "4":
                self.explore_sound_level()
            elif choice == "5":
                self.explore_pattern_level()
            elif choice == "6":
                self.explore_scene_level()
            elif choice == "7":
                self.view_relationships_diagram()
            elif choice == "8":
                print("\nExiting visualizer...")
                break
            else:
                print("\nInvalid choice. Please select 1-8.")

    def view_complete_hierarchy(self):
        """Display the complete project hierarchy as a tree"""
        print("\n" + "="*70)
        print("COMPLETE PROJECT HIERARCHY")
        print("="*70 + "\n")

        project = self.demo_project

        print(f"📦 PROJECT: {project.name}")
        print(f"│  ├─ Tempo: {project.tempo} BPM")
        print(f"│  ├─ Swing: {project.swing}%")
        print(f"│  └─ Groups: {len(project.groups)}\n")

        print("├─── 🎛️  GROUPS:")
        for i, group in enumerate(project.groups[:3]):  # Show first 3
            active_sounds = len(group.get_active_sounds())
            print(f"│    ├── Group {chr(65+i)}: {group.name} ({active_sounds}/16 sounds)")

            # Show sounds in this group
            if active_sounds > 0:
                for j, sound in enumerate(group.sounds[:16]):
                    if sound:
                        print(f"│    │   ├── 🔊 Sound {j+1}: {sound.name} (Pad {j+1})")
                        print(f"│    │   │   ├── Type: {sound.sound_type}")
                        print(f"│    │   │   ├── Volume: {int(sound.volume * 100)}%")
                        print(f"│    │   │   └── Color: {sound.color}")

        print("│")
        print("├─── 🎬 SCENES:")
        for scene in project.scenes:
            active = len(scene.get_active_groups())
            print(f"│    ├── {scene.name} (Scene {scene.index + 1})")
            print(f"│    │   └── Active Groups: {active}/8")

        print("│")
        print("└─── 🎼 ARRANGER:")
        print("     └── Timeline-based arrangement")
        print("         └── Sections reference Scenes above")

        input("\nPress Enter to continue...")

    def explore_project_level(self):
        """Deep dive into Project level"""
        print("\n" + "="*70)
        print("PROJECT LEVEL EXPLORATION")
        print("="*70 + "\n")

        project = self.demo_project

        print("📦 PROJECT OVERVIEW:")
        print("-" * 70)
        print(f"Name: {project.name}")
        print(f"Tempo: {project.tempo} BPM")
        print(f"Swing: {project.swing}%")
        print(f"Current Group: {project.get_current_group().name}")
        print()

        print("📊 PROJECT CONTENTS:")
        print("-" * 70)
        print(f"Groups: {len(project.groups)} (A-H)")
        print(f"Scenes: {len(project.scenes)}")
        print()

        print("🎛️  GROUPS SUMMARY:")
        print("-" * 70)
        for i, group in enumerate(project.groups[:8]):
            active = len(group.get_active_sounds())
            status = "●" if active > 0 else "○"
            print(f"  {status} Group {chr(65+i)}: {group.name:15s} ({active:2d}/16 sounds)")

        print()
        print("🎬 SCENES SUMMARY:")
        print("-" * 70)
        for scene in project.scenes:
            active = len(scene.get_active_groups())
            print(f"  • {scene.name:10s} - {active}/8 groups active")

        print()
        print("💡 KEY INSIGHT:")
        print("-" * 70)
        print("The Project is the CONTAINER for everything.")
        print("When you save a .mproj file, this entire structure is saved.")

        input("\nPress Enter to continue...")

    def explore_group_level(self):
        """Deep dive into Group level"""
        print("\n" + "="*70)
        print("GROUP LEVEL EXPLORATION")
        print("="*70 + "\n")

        # Let user select a group
        print("Select a Group to explore:")
        for i in range(3):  # Show first 3 groups with content
            group = self.demo_project.groups[i]
            active = len(group.get_active_sounds())
            print(f"  {i+1}. Group {chr(65+i)}: {group.name} ({active}/16 sounds)")

        choice = input("\nSelect group (1-3): ").strip()

        try:
            group_idx = int(choice) - 1
            if group_idx < 0 or group_idx >= 3:
                raise ValueError
        except:
            print("Invalid selection.")
            return

        group = self.demo_project.groups[group_idx]

        print(f"\n🎛️  GROUP {chr(65+group_idx)}: {group.name}")
        print("="*70)
        print()

        print("GROUP PROPERTIES:")
        print("-" * 70)
        info = group.get_info()
        for key, value in info.items():
            print(f"  {key.title()}: {value}")

        print()
        print("🔊 SOUNDS IN THIS GROUP:")
        print("-" * 70)
        print("Pad | Sound Name      | Type   | Volume | Color")
        print("----|-----------------|--------|--------|--------")

        for i, sound in enumerate(group.sounds[:16]):
            if sound:
                vol_pct = int(sound.volume * 100)
                print(f" {i+1:2d} | {sound.name:15s} | {sound.sound_type:6s} | {vol_pct:3d}%   | {sound.color}")
            else:
                print(f" {i+1:2d} | (empty)         |        |        |")

        print()
        print("💡 KEY INSIGHT:")
        print("-" * 70)
        print(f"When you press pads 1-16 with Group {chr(65+group_idx)} selected,")
        print("these are the sounds that will play!")
        print()
        print(f"Switch to Group {chr(65+group_idx+1)} and the SAME pads trigger DIFFERENT sounds.")

        input("\nPress Enter to continue...")

    def explore_sound_level(self):
        """Deep dive into Sound level"""
        print("\n" + "="*70)
        print("SOUND LEVEL EXPLORATION")
        print("="*70 + "\n")

        # Show sounds from drum group
        drums = self.demo_project.groups[0]

        print(f"Exploring sounds in Group A: {drums.name}\n")

        active_sounds = [(i, s) for i, s in enumerate(drums.sounds) if s]

        if not active_sounds:
            print("No sounds in this group.")
            input("\nPress Enter to continue...")
            return

        print("Select a Sound to explore:")
        for idx, (i, sound) in enumerate(active_sounds, 1):
            print(f"  {idx}. Pad {i+1}: {sound.name} ({sound.sound_type})")

        choice = input(f"\nSelect sound (1-{len(active_sounds)}): ").strip()

        try:
            sound_idx = int(choice) - 1
            if sound_idx < 0 or sound_idx >= len(active_sounds):
                raise ValueError
        except:
            print("Invalid selection.")
            return

        pad_num, sound = active_sounds[sound_idx]

        print(f"\n🔊 SOUND: {sound.name}")
        print("="*70)
        print()

        print("SOUND PROPERTIES:")
        print("-" * 70)
        info = sound.get_info()
        for key, value in info.items():
            print(f"  {key.title()}: {value}")

        print()
        print("🎚️  ENVELOPE (ADSR):")
        print("-" * 70)
        print(f"  Attack:  {sound.attack:.3f} sec")
        print(f"  Decay:   {sound.decay:.3f} sec")
        print(f"  Sustain: {sound.sustain:.2f} (0-1)")
        print(f"  Release: {sound.release:.3f} sec")

        print()
        print("📊 VISUAL ENVELOPE:")
        print("-" * 70)
        self._visualize_envelope(sound)

        print()
        print("🎮 SIMULATION:")
        print("-" * 70)
        print(f"Triggering {sound.name} at 80% velocity...")
        result = sound.trigger(velocity=0.8)
        print(f"  ✓ Sound triggered!")
        print(f"  → Effective volume: {result['volume']:.2f}")
        print(f"  → Pitch: {result['pitch']} semitones")

        print()
        print("💡 KEY INSIGHT:")
        print("-" * 70)
        print("Each Sound is INDEPENDENT with its own:")
        print("  • Sample or synthesizer engine")
        print("  • Volume, pan, pitch settings")
        print("  • Envelope (ADSR)")
        print("  • Effect plug-ins")
        print(f"\nThis sound is triggered when you hit Pad {pad_num + 1}")
        print(f"in Group A ({drums.name}).")

        input("\nPress Enter to continue...")

    def _visualize_envelope(self, sound):
        """Visualize ADSR envelope"""
        height = 5
        width = 40

        # Simple ADSR visualization
        a_width = int(sound.attack * 20)
        d_width = int(sound.decay * 15)
        s_width = 15
        r_width = int(sound.release * 20)

        a_width = max(1, min(a_width, 10))
        d_width = max(1, min(d_width, 10))
        r_width = max(1, min(r_width, 10))

        sustain_level = int(sound.sustain * height)

        # Draw envelope
        for row in range(height, -1, -1):
            line = ""
            level = row / height

            # Attack phase
            for col in range(a_width):
                if col / a_width >= level:
                    line += "▓"
                else:
                    line += " "

            # Decay phase
            for col in range(d_width):
                progress = col / d_width
                current_level = 1.0 - (progress * (1.0 - sound.sustain))
                if current_level >= level:
                    line += "▓"
                else:
                    line += " "

            # Sustain phase
            for col in range(s_width):
                if sound.sustain >= level:
                    line += "▓"
                else:
                    line += " "

            # Release phase
            for col in range(r_width):
                progress = col / r_width
                current_level = sound.sustain * (1.0 - progress)
                if current_level >= level:
                    line += "▓"
                else:
                    line += " "

            print(f"  {line}")

        # Labels
        labels = f"  {'A':<{a_width}}{'D':<{d_width}}{'S':<{s_width}}{'R':<{r_width}}"
        print(labels)

    def explore_pattern_level(self):
        """Deep dive into Pattern level"""
        print("\n" + "="*70)
        print("PATTERN LEVEL EXPLORATION")
        print("="*70 + "\n")

        # Create example pattern
        pattern = Pattern.create_basic_beat()

        print(f"🎹 PATTERN: {pattern.name}")
        print("="*70)
        print()

        print("PATTERN PROPERTIES:")
        print("-" * 70)
        info = pattern.get_info()
        for key, value in info.items():
            print(f"  {key.title()}: {value}")

        print()
        print("🎵 EVENTS IN THIS PATTERN:")
        print("-" * 70)
        print("\nBeat | Pad | Sound   | Vel% | Duration | Visual")
        print("-----|-----|---------|------|----------|-------------")

        sound_names = ["Kick", "Snare", "HH", "Pad4", "Pad5"]

        for time, pad, vel, dur in sorted(pattern.events):
            beat = time + 1
            sound = sound_names[pad] if pad < len(sound_names) else f"Pad{pad+1}"
            vel_pct = int(vel * 100)
            visual = "●" * int(vel * 8)
            print(f" {beat:3.1f}  |  {pad+1:2d}  | {sound:7s} | {vel_pct:3d}% | {dur:.2f}s    | {visual}")

        print()
        print("📊 PATTERN GRID (Piano Roll Style):")
        print("-" * 70)
        self._visualize_pattern_grid(pattern)

        print()
        print("💡 KEY INSIGHT:")
        print("-" * 70)
        print("A Pattern is a SEQUENCE of Events:")
        print("  • Event = One note/hit")
        print("  • Pattern = Collection of Events over time")
        print("  • This Pattern plays sounds from its parent Group")
        print()
        print("Each Group can have MANY patterns (up to 64!)")
        print("Use different patterns for Verse, Chorus, Fills, etc.")

        input("\nPress Enter to continue...")

    def _visualize_pattern_grid(self, pattern):
        """Visualize pattern as a grid"""
        beats = int(pattern.length_beats)
        max_pad = max([e[1] for e in pattern.events]) if pattern.events else 0

        print("\n     ", end="")
        for beat in range(beats):
            print(f" {beat+1}   ", end="")
        print()

        for pad in range(max_pad + 1):
            sound_names = ["Kick ", "Snare", "HH   "]
            sound = sound_names[pad] if pad < len(sound_names) else f"Pad{pad+1:2d}"
            print(f" {sound} |", end="")

            for beat in range(beats):
                # Check if there's an event at this beat/pad
                has_event = False
                velocity = 0
                for time, p, vel, dur in pattern.events:
                    if abs(time - beat) < 0.01 and p == pad:
                        has_event = True
                        velocity = vel
                        break

                if has_event:
                    if velocity > 0.8:
                        print(" ●● |", end="")
                    elif velocity > 0.5:
                        print(" ●  |", end="")
                    else:
                        print(" ○  |", end="")
                else:
                    print("    |", end="")
            print()

    def explore_scene_level(self):
        """Deep dive into Scene level"""
        print("\n" + "="*70)
        print("SCENE LEVEL EXPLORATION")
        print("="*70 + "\n")

        print("Select a Scene to explore:")
        for i, scene in enumerate(self.demo_project.scenes, 1):
            active = len(scene.get_active_groups())
            print(f"  {i}. {scene.name} ({active}/8 groups active)")

        choice = input(f"\nSelect scene (1-{len(self.demo_project.scenes)}): ").strip()

        try:
            scene_idx = int(choice) - 1
            if scene_idx < 0 or scene_idx >= len(self.demo_project.scenes):
                raise ValueError
        except:
            print("Invalid selection.")
            return

        scene = self.demo_project.scenes[scene_idx]

        print(f"\n🎬 SCENE: {scene.name}")
        print("="*70)
        print()

        print("SCENE PROPERTIES:")
        print("-" * 70)
        info = scene.get_info()
        for key, value in info.items():
            print(f"  {key.title()}: {value}")

        print()
        print("🎛️  PATTERN ASSIGNMENTS:")
        print("-" * 70)
        print("\nGroup | Status | Pattern")
        print("------|--------|----------")

        for i in range(8):
            group = self.demo_project.groups[i]
            pattern_idx = scene.get_pattern_for_group(i)

            if pattern_idx is not None:
                status = "🟢 Active"
                pattern_str = f"Pattern {pattern_idx + 1}"
            else:
                status = "⚫ Silent"
                pattern_str = "(none)"

            print(f"  {chr(65+i)}   | {status} | {pattern_str}")

        print()
        print("💡 KEY INSIGHT:")
        print("-" * 70)
        print("A Scene is a SNAPSHOT of which Pattern plays in each Group.")
        print()
        print("Think of it like this:")
        print(f"  '{scene.name}' = ")
        for group_idx in scene.get_active_groups():
            pattern_idx = scene.get_pattern_for_group(group_idx)
            group_name = self.demo_project.groups[group_idx].name
            print(f"    • Group {chr(65+group_idx)} ({group_name}) plays Pattern {pattern_idx + 1}")
        print()
        print("When you trigger this Scene, all assigned Patterns play together!")
        print("This creates your Intro, Verse, Chorus, etc.")

        input("\nPress Enter to continue...")

    def view_relationships_diagram(self):
        """Show relationships between objects"""
        print("\n" + "="*70)
        print("OBJECT RELATIONSHIPS DIAGRAM")
        print("="*70 + "\n")

        print("🔗 HOW OBJECTS RELATE TO EACH OTHER:")
        print("="*70)
        print("""
        PROJECT (1 per file)
        │
        ├─── Contains ──→ GROUPS (8 per project: A-H)
        │                  │
        │                  ├─── Contains ──→ SOUNDS (16 per group)
        │                  │                  │
        │                  │                  └─── Mapped to ──→ PADS (16 physical pads)
        │                  │
        │                  └─── Contains ──→ PATTERNS (up to 64 per group)
        │                                     │
        │                                     └─── Contains ──→ EVENTS (note hits)
        │
        └─── Contains ──→ SCENES (up to 64 per project)
                          │
                          └─── References ──→ PATTERNS from Groups
                                              │
                                              └─── Used in ──→ SECTIONS (in Arranger)


        🔑 KEY RELATIONSHIPS:
        ═══════════════════

        1. CONTAINMENT (Parent → Child):
           Project ⊃ Group ⊃ Sound
           Project ⊃ Group ⊃ Pattern ⊃ Event
           Project ⊃ Scene

        2. REFERENCE (Points to):
           Scene → Pattern (doesn't own it, just points to it)
           Section → Scene (doesn't own it, just points to it)

        3. MAPPING (Physical Connection):
           Pad ↔ Sound (1-to-1 per Group)
           Pad 1 plays Sound 1 in current Group

        4. ACTIVATION (Trigger):
           Pressing Pad → Triggers Sound
           Triggering Scene → Plays multiple Patterns
           Playing Pattern → Triggers Events → Triggers Sounds
        """)

        print("\n" + "="*70)
        print("🎮 WORKFLOW RELATIONSHIPS:")
        print("="*70)
        print("""
        CREATION FLOW (Ideas View):
        ────────────────────────────
        Load Sound → Assign to Pad in Group
                  ↓
        Create Pattern with Events
                  ↓
        Combine Patterns into Scene
                  ↓
        Trigger Scene to hear it


        ARRANGEMENT FLOW (Arranger View):
        ──────────────────────────────────
        Create Scenes (above)
                  ↓
        Place Sections on Timeline
        (Sections reference Scenes)
                  ↓
        Arrange song structure
                  ↓
        Export audio
        """)

        print("\n" + "="*70)
        print("💡 UNDERSTANDING THE DIFFERENCES:")
        print("="*70)
        print("""
        SOUND vs PATTERN:
        • Sound = What plays (audio/synth)
        • Pattern = When/how it plays (timing sequence)

        SCENE vs SECTION:
        • Scene = Which patterns play together (the content)
        • Section = When/where Scene plays on timeline (the placement)

        GROUP vs PATTERN:
        • Group = Container for Sounds (the instruments)
        • Pattern = Sequence for playing those Sounds (the notes)

        IDEAS VIEW vs ARRANGER VIEW:
        • Ideas View = Create and experiment (no timeline)
        • Arranger View = Arrange and finalize (with timeline)
        """)

        input("\nPress Enter to continue...")


def main():
    """Run the hierarchy visualizer"""
    visualizer = HierarchyVisualizer()
    visualizer.start()


if __name__ == "__main__":
    main()
