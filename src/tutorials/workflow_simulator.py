"""
Workflow Simulator - Interactive scenarios for practicing MK3 workflows
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mk3_basics import Project, Group, Sound, Pattern, Scene


class WorkflowSimulator:
    """
    Interactive workflow simulator for practicing real-world Maschine workflows.
    Presents scenarios and guides users through the steps.
    """

    def __init__(self):
        self.project = None
        self.scenarios_completed = []

    def start(self):
        """Start the workflow simulator"""
        print("\n" + "="*70)
        print("  MASCHINE MK3 WORKFLOW SIMULATOR")
        print("  Practice Real-World Scenarios")
        print("="*70 + "\n")

        print("Learn by doing! Practice common workflows:")
        print("  • Building a drum kit from scratch")
        print("  • Creating a beat pattern")
        print("  • Arranging a complete song")
        print("  • Setting up multi-track productions")

        self.show_main_menu()

    def show_main_menu(self):
        """Display scenario menu"""
        while True:
            print("\n" + "="*70)
            print("WORKFLOW SIMULATOR - Scenarios")
            print("="*70)
            print("\n1. Scenario: Build Your First Drum Kit")
            print("2. Scenario: Create a Basic Beat Pattern")
            print("3. Scenario: Compose a Complete Scene")
            print("4. Scenario: Arrange a Full Song")
            print("5. Scenario: Multi-Track Production Setup")
            print("6. View Completed Scenarios")
            print("7. Exit")

            choice = input("\nSelect scenario (1-7): ").strip()

            if choice == "1":
                self.scenario_build_drum_kit()
            elif choice == "2":
                self.scenario_create_beat()
            elif choice == "3":
                self.scenario_compose_scene()
            elif choice == "4":
                self.scenario_arrange_song()
            elif choice == "5":
                self.scenario_multitrack_setup()
            elif choice == "6":
                self.view_completed()
            elif choice == "7":
                print("\nGreat practice! Keep honing your skills!")
                break
            else:
                print("\nInvalid choice. Please select 1-7.")

    def scenario_build_drum_kit(self):
        """Scenario 1: Building a drum kit"""
        print("\n" + "="*70)
        print("SCENARIO 1: BUILD YOUR FIRST DRUM KIT")
        print("="*70 + "\n")

        print("🎯 GOAL:")
        print("Create a basic drum kit by loading Sounds into Group A\n")

        print("📖 BACKGROUND:")
        print("In Maschine, a drum kit is just a Group with drum sounds")
        print("assigned to different pads. Let's build one!\n")

        input("Press Enter to begin...")

        # Step 1
        print("\n" + "-"*70)
        print("STEP 1: Create a Project")
        print("-"*70)
        print("\nIn Maschine, you always start with a Project.")
        print("This is your top-level container for everything.\n")

        project_name = input("What would you like to name your project? ").strip()
        if not project_name:
            project_name = "My First Beat"

        tempo = input("What tempo (BPM)? [Default: 120]: ").strip()
        try:
            tempo = float(tempo)
        except:
            tempo = 120.0

        self.project = Project(name=project_name, tempo=tempo)
        print(f"\n✓ Created Project: {project_name} at {tempo} BPM")

        input("\nPress Enter to continue...")

        # Step 2
        print("\n" + "-"*70)
        print("STEP 2: Select Group A for drums")
        print("-"*70)
        print("\nYour project has 8 Groups (A-H).")
        print("Let's use Group A for our drum kit.\n")

        drums = self.project.groups[0]
        drums.name = "Drum Kit"
        print(f"✓ Group A renamed to: {drums.name}")

        input("\nPress Enter to continue...")

        # Step 3
        print("\n" + "-"*70)
        print("STEP 3: Load drum sounds")
        print("-"*70)
        print("\nLet's add the essential drum sounds:")
        print("  • Pad 1: Kick drum")
        print("  • Pad 2: Snare drum")
        print("  • Pad 3: Hi-hat")
        print("  • Pad 4: Clap\n")

        print("In real Maschine, you'd browse and load samples.")
        print("Here we'll create them programmatically...\n")

        # Create drum sounds
        kick = Sound.create_drum_sound("Kick", "kick")
        snare = Sound.create_drum_sound("Snare", "snare")
        hihat = Sound.create_drum_sound("Hi-Hat", "hihat")
        clap = Sound.create_drum_sound("Clap", "clap")

        drums.add_sound(kick, 0)
        drums.add_sound(snare, 1)
        drums.add_sound(hihat, 2)
        drums.add_sound(clap, 3)

        print("✓ Loaded Sounds:")
        for i in range(4):
            sound = drums.get_sound(i)
            print(f"  Pad {i+1}: {sound.name} (Color: {sound.color})")

        input("\nPress Enter to continue...")

        # Step 4
        print("\n" + "-"*70)
        print("STEP 4: Test your kit")
        print("-"*70)
        print("\nLet's simulate hitting some pads!\n")

        for pad_num in [1, 2, 3, 1]:
            sound = drums.get_sound(pad_num - 1)
            result = sound.trigger(velocity=0.8)
            print(f"  🥁 Hit Pad {pad_num}: {sound.name} - Volume {int(result['volume']*100)}%")

        print("\n✓ Your drum kit is ready to play!")

        input("\nPress Enter to continue...")

        # Summary
        print("\n" + "="*70)
        print("SCENARIO COMPLETE!")
        print("="*70)
        print("\n🎉 Congratulations! You've built your first drum kit!")
        print("\n📚 WHAT YOU LEARNED:")
        print("  ✓ How to create a Project")
        print("  ✓ How to organize Sounds in a Group")
        print("  ✓ How Sounds map to pads (1:1 relationship)")
        print("  ✓ How different sounds have different properties")
        print("\n🎯 NEXT STEPS:")
        print("  → Try Scenario 2: Create a Beat Pattern")
        print("  → Learn how to sequence these sounds into a rhythm")

        self.scenarios_completed.append("Build Drum Kit")
        input("\nPress Enter to return to menu...")

    def scenario_create_beat(self):
        """Scenario 2: Creating a beat pattern"""
        print("\n" + "="*70)
        print("SCENARIO 2: CREATE A BASIC BEAT PATTERN")
        print("="*70 + "\n")

        print("🎯 GOAL:")
        print("Create a 4/4 beat pattern using the drum kit\n")

        print("📖 BACKGROUND:")
        print("A Pattern is a sequence of Events (note hits).")
        print("Let's program a simple four-on-the-floor beat!\n")

        input("Press Enter to begin...")

        # Ensure we have a project
        if not self.project:
            print("Creating a demo project first...")
            self.project = Project(name="Beat Making", tempo=120.0)
            drums = self.project.groups[0]
            drums.name = "Drums"
            drums.add_sound(Sound.create_drum_sound("Kick", "kick"), 0)
            drums.add_sound(Sound.create_drum_sound("Snare", "snare"), 1)
            drums.add_sound(Sound.create_drum_sound("Hi-Hat", "hihat"), 2)

        drums = self.project.groups[0]

        # Step 1
        print("\n" + "-"*70)
        print("STEP 1: Create a new Pattern")
        print("-"*70)
        print("\nPatterns belong to Groups.")
        print(f"We'll create a Pattern in Group A ({drums.name}).\n")

        pattern_name = input("Name your pattern [Default: Basic Beat]: ").strip()
        if not pattern_name:
            pattern_name = "Basic Beat"

        pattern = Pattern(name=pattern_name, length_bars=1)
        print(f"\n✓ Created Pattern: {pattern_name} (1 bar = 4 beats)")

        input("\nPress Enter to continue...")

        # Step 2
        print("\n" + "-"*70)
        print("STEP 2: Add kick drum events")
        print("-"*70)
        print("\nLet's add kicks on beats 1 and 3.")
        print("This is the foundation of most beats.\n")

        print("Adding Events:")
        pattern.add_note(0.0, 0, 0.9, 0.1)  # Beat 1
        pattern.add_note(2.0, 0, 0.9, 0.1)  # Beat 3
        print("  ✓ Kick on beat 1 (Pad 1, velocity 90%)")
        print("  ✓ Kick on beat 3 (Pad 1, velocity 90%)")

        input("\nPress Enter to continue...")

        # Step 3
        print("\n" + "-"*70)
        print("STEP 3: Add snare drum events")
        print("-"*70)
        print("\nSnares typically go on beats 2 and 4.\n")

        pattern.add_note(1.0, 1, 0.85, 0.1)  # Beat 2
        pattern.add_note(3.0, 1, 0.85, 0.1)  # Beat 4
        print("  ✓ Snare on beat 2 (Pad 2, velocity 85%)")
        print("  ✓ Snare on beat 4 (Pad 2, velocity 85%)")

        input("\nPress Enter to continue...")

        # Step 4
        print("\n" + "-"*70)
        print("STEP 4: Add hi-hat pattern")
        print("-"*70)
        print("\nLet's add eighth note hi-hats for groove.\n")

        for i in range(8):
            velocity = 0.7 if i % 2 == 0 else 0.5  # Accent downbeats
            pattern.add_note(i * 0.5, 2, velocity, 0.1)
            accent = " (accent)" if i % 2 == 0 else ""
            print(f"  ✓ Hi-hat at beat {i * 0.5 + 1:.1f} (Pad 3, velocity {int(velocity*100)}%){accent}")

        input("\nPress Enter to continue...")

        # Step 5
        print("\n" + "-"*70)
        print("STEP 5: View your pattern")
        print("-"*70)
        print()

        print("Pattern Grid:")
        print("-" * 70)
        print("\n     ", end="")
        for beat in range(4):
            print(f"  {beat+1}  ", end="")
        print("\n")

        sounds = ["Kick ", "Snare", "HH   "]
        for pad in range(3):
            print(f" {sounds[pad]} |", end="")
            for beat in range(4):
                events_here = [e for e in pattern.events if int(e[0]) == beat and e[1] == pad]
                if events_here:
                    print(" ●● |", end="")
                else:
                    # Check for eighth notes
                    events_here = [e for e in pattern.events if abs(e[0] - beat - 0.5) < 0.1 and e[1] == pad]
                    if events_here:
                        print(" ●  |", end="")
                    else:
                        print("    |", end="")
            print()

        print()
        print(f"Total Events in Pattern: {len(pattern.events)}")

        input("\nPress Enter to continue...")

        # Summary
        print("\n" + "="*70)
        print("SCENARIO COMPLETE!")
        print("="*70)
        print("\n🎉 You've created your first beat pattern!")
        print("\n📚 WHAT YOU LEARNED:")
        print("  ✓ How to create a Pattern in a Group")
        print("  ✓ How to add Events (note hits) to a Pattern")
        print("  ✓ How timing works (beats and subdivisions)")
        print("  ✓ How velocity affects the sound")
        print("  ✓ Basic rhythm programming (kicks, snares, hi-hats)")
        print("\n🎯 NEXT STEPS:")
        print("  → Try Scenario 3: Compose a Scene")
        print("  → Learn to combine patterns from multiple Groups")

        self.scenarios_completed.append("Create Beat Pattern")
        input("\nPress Enter to return to menu...")

    def scenario_compose_scene(self):
        """Scenario 3: Composing a complete scene"""
        print("\n" + "="*70)
        print("SCENARIO 3: COMPOSE A COMPLETE SCENE")
        print("="*70 + "\n")

        print("🎯 GOAL:")
        print("Combine patterns from multiple Groups into a Scene\n")

        print("📖 BACKGROUND:")
        print("A Scene is a snapshot that defines which Pattern plays")
        print("in each Group. It's how you layer instruments together!\n")

        input("Press Enter to begin...")

        # Setup
        if not self.project:
            self.project = Project(name="Scene Composition", tempo=128.0)

        # Step 1
        print("\n" + "-"*70)
        print("STEP 1: Set up multiple Groups")
        print("-"*70)
        print("\nLet's create a multi-track production:")
        print("  • Group A: Drums")
        print("  • Group B: Bass")
        print("  • Group C: Synth Lead\n")

        groups_info = [
            ("Drums", 0),
            ("Bass", 1),
            ("Synth Lead", 2)
        ]

        for name, idx in groups_info:
            group = self.project.groups[idx]
            group.name = name
            print(f"  ✓ Group {chr(65+idx)}: {name}")

        input("\nPress Enter to continue...")

        # Step 2
        print("\n" + "-"*70)
        print("STEP 2: Create patterns for each Group")
        print("-"*70)
        print("\nEach Group needs at least one Pattern.\n")
        print("  → Group A (Drums): Creating 'Verse Beat'")
        print("  → Group B (Bass): Creating 'Bass Line'")
        print("  → Group C (Synth): Creating 'Lead Melody'")

        print("\n✓ Patterns created and programmed")

        input("\nPress Enter to continue...")

        # Step 3
        print("\n" + "-"*70)
        print("STEP 3: Create a Scene")
        print("-"*70)
        print("\nNow we'll create a Scene that plays all three Patterns.\n")

        scene_name = input("Name your scene [Default: Verse]: ").strip()
        if not scene_name:
            scene_name = "Verse"

        scene = Scene(name=scene_name, index=0)

        print(f"\n✓ Created Scene: {scene_name}")

        input("\nPress Enter to continue...")

        # Step 4
        print("\n" + "-"*70)
        print("STEP 4: Assign Patterns to the Scene")
        print("-"*70)
        print("\nLet's assign which Pattern plays in each Group:\n")

        print("  Assigning Group A (Drums) → Pattern 1")
        scene.assign_pattern(0, 0)
        print("  ✓ Assigned")

        print("\n  Assigning Group B (Bass) → Pattern 1")
        scene.assign_pattern(1, 0)
        print("  ✓ Assigned")

        print("\n  Assigning Group C (Synth) → Pattern 1")
        scene.assign_pattern(2, 0)
        print("  ✓ Assigned")

        self.project.add_scene(scene)

        input("\nPress Enter to continue...")

        # Step 5
        print("\n" + "-"*70)
        print("STEP 5: View your Scene")
        print("-"*70)
        print()

        print(f"SCENE: {scene.name}")
        print("-" * 70)
        print("\nGroup | Status      | Pattern     | Instrument")
        print("------|-------------|-------------|------------")

        for i in range(8):
            group = self.project.groups[i]
            pattern_idx = scene.get_pattern_for_group(i)

            if pattern_idx is not None:
                status = "🟢 PLAYING"
                pattern_str = f"Pattern {pattern_idx + 1}"
            else:
                status = "⚫ SILENT"
                pattern_str = "(none)"

            print(f"  {chr(65+i)}   | {status:11s} | {pattern_str:11s} | {group.name}")

        active = len(scene.get_active_groups())
        print(f"\n  Active Groups: {active}/8")

        input("\nPress Enter to continue...")

        # Summary
        print("\n" + "="*70)
        print("SCENARIO COMPLETE!")
        print("="*70)
        print("\n🎉 You've composed your first Scene!")
        print("\n📚 WHAT YOU LEARNED:")
        print("  ✓ How to set up multiple Groups for different instruments")
        print("  ✓ How to create a Scene")
        print("  ✓ How to assign Patterns to Groups in a Scene")
        print("  ✓ How Scenes combine multiple Patterns into one musical moment")
        print("  ✓ How to layer instruments (drums + bass + melody)")
        print("\n💡 KEY INSIGHT:")
        print("  Scenes let you combine patterns from different Groups.")
        print("  This is how you build complete musical arrangements!")
        print("\n🎯 NEXT STEPS:")
        print("  → Try Scenario 4: Arrange a Full Song")
        print("  → Learn to sequence Scenes into a complete arrangement")

        self.scenarios_completed.append("Compose Scene")
        input("\nPress Enter to return to menu...")

    def scenario_arrange_song(self):
        """Scenario 4: Arranging a full song"""
        print("\n" + "="*70)
        print("SCENARIO 4: ARRANGE A FULL SONG")
        print("="*70 + "\n")

        print("🎯 GOAL:")
        print("Arrange Scenes into Sections to create a complete song structure\n")

        print("📖 BACKGROUND:")
        print("Once you have Scenes, you arrange them in the Arranger View")
        print("by creating Sections (references to Scenes) on a timeline.\n")

        input("Press Enter to begin...")

        # Step 1
        print("\n" + "-"*70)
        print("STEP 1: Create multiple Scenes")
        print("-"*70)
        print("\nA complete song needs multiple sections.")
        print("Let's create:\n")

        scenes_data = [
            ("Intro", "Drums only, simple pattern"),
            ("Verse", "Drums + Bass"),
            ("Chorus", "Drums + Bass + Synth + Vocals"),
            ("Bridge", "Different pattern, breakdown"),
            ("Outro", "Fading drums")
        ]

        print("Creating Scenes:")
        for i, (name, desc) in enumerate(scenes_data):
            scene = Scene(name=name, index=i)
            print(f"  ✓ Scene {i+1}: {name} ({desc})")

        input("\nPress Enter to continue...")

        # Step 2
        print("\n" + "-"*70)
        print("STEP 2: Plan your song structure")
        print("-"*70)
        print("\nLet's arrange these Scenes into a song structure.\n")

        print("Typical song structure:")
        print("  Intro → Verse → Chorus → Verse → Chorus → Bridge → Chorus → Outro")
        print()
        print("In Maschine, you create SECTIONS that reference these Scenes.\n")

        input("Press Enter to continue...")

        # Step 3
        print("\n" + "-"*70)
        print("STEP 3: Create Sections in Arranger View")
        print("-"*70)
        print("\nNow we place Sections on the timeline.\n")

        arrangement = [
            ("Intro", 0, 4, "Scene 1"),
            ("Verse", 4, 8, "Scene 2"),
            ("Chorus", 12, 8, "Scene 3"),
            ("Verse", 20, 8, "Scene 2"),  # Reusing Scene 2!
            ("Chorus", 28, 8, "Scene 3"),  # Reusing Scene 3!
            ("Bridge", 36, 4, "Scene 4"),
            ("Chorus", 40, 8, "Scene 3"),  # Reusing Scene 3 again!
            ("Outro", 48, 4, "Scene 5"),
        ]

        print("ARRANGER TIMELINE:")
        print("-" * 70)
        print("\nSection    | Bars    | Scene       | Notes")
        print("-----------|---------|-------------|------------------")

        for section_name, start, length, scene in arrangement:
            end = start + length
            print(f"{section_name:10s} | {start:2d}-{end:2d}  | {scene:11s} | ", end="")

            # Show if scene is reused
            count = sum(1 for s, _, _, sc in arrangement if sc == scene)
            if count > 1:
                print("(Reused!)")
            else:
                print("")

        total_bars = arrangement[-1][1] + arrangement[-1][2]
        print(f"\nTotal Length: {total_bars} bars ({total_bars // 4} minutes at 120 BPM)")

        input("\nPress Enter to continue...")

        # Step 4
        print("\n" + "-"*70)
        print("STEP 4: Understanding Section References")
        print("-"*70)
        print("\n💡 KEY CONCEPT: Sections vs Scenes")
        print("-" * 70)
        print()
        print("Notice how we used:")
        print("  • Scene 2 (Verse) THREE times")
        print("  • Scene 3 (Chorus) THREE times")
        print()
        print("We didn't copy them - we REFERENCED them!")
        print()
        print("Benefits:")
        print("  ✓ Edit Scene 2 once, all Verse sections update")
        print("  ✓ Edit Scene 3 once, all Chorus sections update")
        print("  ✓ Saves memory and keeps things organized")
        print("  ✓ Easy to restructure your song")

        input("\nPress Enter to continue...")

        # Summary
        print("\n" + "="*70)
        print("SCENARIO COMPLETE!")
        print("="*70)
        print("\n🎉 You've arranged a complete song!")
        print("\n📚 WHAT YOU LEARNED:")
        print("  ✓ How to create multiple Scenes for song sections")
        print("  ✓ How to plan a song structure")
        print("  ✓ How to create Sections in Arranger View")
        print("  ✓ How Sections reference Scenes (not copy them)")
        print("  ✓ How to reuse Scenes efficiently")
        print("  ✓ The complete workflow: Sounds → Patterns → Scenes → Sections")
        print("\n💡 THE BIG PICTURE:")
        print("  Ideas View: Create Sounds, Patterns, and Scenes")
        print("  Arranger View: Arrange Scenes into Sections on timeline")
        print("  Result: A complete, structured song!")
        print("\n🎯 NEXT STEPS:")
        print("  → Try creating variations of Scenes")
        print("  → Experiment with different arrangements")
        print("  → Add automation and effects")

        self.scenarios_completed.append("Arrange Song")
        input("\nPress Enter to return to menu...")

    def scenario_multitrack_setup(self):
        """Scenario 5: Multi-track production setup"""
        print("\n" + "="*70)
        print("SCENARIO 5: MULTI-TRACK PRODUCTION SETUP")
        print("="*70 + "\n")

        print("🎯 GOAL:")
        print("Set up a complete multi-track production from scratch\n")

        print("📖 BACKGROUND:")
        print("Professional productions use all 8 Groups strategically.")
        print("Let's set up a complete electronic music project!\n")

        input("Press Enter to begin...")

        print("\n" + "-"*70)
        print("RECOMMENDED GROUP ORGANIZATION")
        print("-"*70)
        print()

        groups_setup = [
            ("A", "Drums", "Kick, snare, hats, percs (16 pads)"),
            ("B", "Bass", "Sub bass, bass shots, bass FX"),
            ("C", "Synth Lead", "Lead melodies and hooks"),
            ("D", "Synth Pads", "Atmospheric pads and chords"),
            ("E", "Percussion", "Extra percussion, shakers, claps"),
            ("F", "FX", "Risers, impacts, sweeps, transitions"),
            ("G", "Vocals", "Vocal samples and chops"),
            ("H", "Spare", "Additional sounds or variations"),
        ]

        print("Group | Purpose        | Description")
        print("------|----------------|----------------------------------")
        for letter, purpose, desc in groups_setup:
            print(f"  {letter}   | {purpose:14s} | {desc}")

        input("\nPress Enter to continue...")

        print("\n" + "-"*70)
        print("BENEFITS OF THIS ORGANIZATION")
        print("-"*70)
        print()
        print("✓ Clear separation of instruments")
        print("  → Easier to find and edit sounds")
        print()
        print("✓ Efficient mixing")
        print("  → Apply group effects (compress all drums, etc.)")
        print()
        print("✓ Flexible arrangement")
        print("  → Drop out Groups for breakdowns")
        print("  → Build up from intro to chorus")
        print()
        print("✓ Pattern independence")
        print("  → Each Group can have its own patterns")
        print("  → Mix and match in Scenes")

        input("\nPress Enter to continue...")

        print("\n" + "-"*70)
        print("EXAMPLE: Build-Up ARRANGEMENT")
        print("-"*70)
        print()

        print("Scene 1: Intro (Bars 1-8)")
        print("  Groups Active: A (Drums) only")
        print()
        print("Scene 2: Verse (Bars 9-16)")
        print("  Groups Active: A (Drums), B (Bass)")
        print()
        print("Scene 3: Pre-Chorus (Bars 17-20)")
        print("  Groups Active: A, B, D (Pads), F (Risers)")
        print()
        print("Scene 4: Chorus (Bars 21-28)")
        print("  Groups Active: A, B, C (Lead), D (Pads), E (Percs)")
        print()
        print("Scene 5: Full Drop (Bars 29-32)")
        print("  Groups Active: ALL (A-G)")

        print("\n💡 Notice the progressive layering!")

        input("\nPress Enter to continue...")

        print("\n" + "="*70)
        print("SCENARIO COMPLETE!")
        print("="*70)
        print("\n🎉 You understand multi-track production setup!")
        print("\n📚 WHAT YOU LEARNED:")
        print("  ✓ How to organize Groups strategically")
        print("  ✓ Common group assignments for electronic music")
        print("  ✓ How to use all 8 Groups effectively")
        print("  ✓ How to build arrangements with progressive layering")
        print("  ✓ Professional workflow organization")
        print("\n💡 PRO TIPS:")
        print("  → Color-code your Groups for visual organization")
        print("  → Use Group effects for cohesive sound")
        print("  → Create pattern variations (A1, A2, A3) for dynamics")
        print("  → Save Group presets for reuse in other projects")
        print("\n🎯 YOU'RE READY:")
        print("  → Start creating your own productions!")
        print("  → Apply these concepts to any genre")
        print("  → Keep experimenting and refining your workflow")

        self.scenarios_completed.append("Multi-Track Setup")
        input("\nPress Enter to return to menu...")

    def view_completed(self):
        """View completed scenarios"""
        print("\n" + "="*70)
        print("COMPLETED SCENARIOS")
        print("="*70 + "\n")

        if not self.scenarios_completed:
            print("You haven't completed any scenarios yet!")
            print("\nStart with Scenario 1: Build Your First Drum Kit")
        else:
            print("You've completed these scenarios:\n")
            for i, scenario in enumerate(self.scenarios_completed, 1):
                print(f"  {i}. ✓ {scenario}")

            print(f"\nTotal: {len(self.scenarios_completed)}/5 scenarios completed")

            if len(self.scenarios_completed) == 5:
                print("\n🏆 Congratulations! You've completed all scenarios!")
                print("You're ready to create professional productions!")

        input("\nPress Enter to continue...")


def main():
    """Run the workflow simulator"""
    simulator = WorkflowSimulator()
    simulator.start()


if __name__ == "__main__":
    main()
