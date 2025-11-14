"""
Mental Model Tutorial - Deep dive into Maschine MK3 concepts
Teaches the hierarchy and relationships between objects
"""

from typing import Dict, List
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mk3_basics import Project, Group, Sound, Pattern, Scene


class MentalModelTutorial:
    """
    Interactive tutorial for understanding the Maschine MK3 mental model.

    Covers:
    - Object hierarchy (Project → Group → Sound)
    - Pattern system and Events
    - Scene composition
    - Arranger workflow
    - Browser organization
    """

    def __init__(self):
        self.current_lesson = 0
        self.lessons = [
            "project_overview",
            "sound_fundamentals",
            "groups_explained",
            "patterns_and_events",
            "scenes_composition",
            "arranger_workflow",
            "complete_hierarchy"
        ]
        self.progress: Dict[str, bool] = {lesson: False for lesson in self.lessons}

    def start(self):
        """Start the mental model tutorial"""
        print("\n" + "="*70)
        print("  MASCHINE MK3 MENTAL MODEL TUTORIAL")
        print("  Understanding the Object Hierarchy")
        print("="*70 + "\n")

        print("Welcome! This tutorial will teach you how to THINK about")
        print("the Maschine MK3 workflow and object structure.\n")

        print("You'll learn:")
        print("  ✓ The complete object hierarchy")
        print("  ✓ How Projects, Groups, Sounds, Patterns, and Scenes relate")
        print("  ✓ The difference between Ideas View and Arranger View")
        print("  ✓ How to think about building a complete song\n")

        input("Press Enter to begin...")
        self.show_main_menu()

    def show_main_menu(self):
        """Display the main lesson menu"""
        while True:
            print("\n" + "="*70)
            print("LESSON MENU")
            print("="*70)
            print("\n1. Project Overview - The Top-Level Container")
            print("2. Sound Fundamentals - Building Blocks")
            print("3. Groups Explained - Organizing Sounds")
            print("4. Patterns & Events - Creating Sequences")
            print("5. Scenes - Combining Patterns")
            print("6. Arranger Workflow - Building a Song")
            print("7. Complete Hierarchy - Putting It All Together")
            print("\n8. Take Quiz - Test Your Understanding")
            print("9. Exit Tutorial")

            choice = input("\nSelect a lesson (1-9): ").strip()

            if choice == "1":
                self.lesson_project_overview()
            elif choice == "2":
                self.lesson_sound_fundamentals()
            elif choice == "3":
                self.lesson_groups_explained()
            elif choice == "4":
                self.lesson_patterns_and_events()
            elif choice == "5":
                self.lesson_scenes_composition()
            elif choice == "6":
                self.lesson_arranger_workflow()
            elif choice == "7":
                self.lesson_complete_hierarchy()
            elif choice == "8":
                self.take_quiz()
            elif choice == "9":
                print("\nThank you for learning! Keep exploring Maschine MK3!")
                break
            else:
                print("\nInvalid choice. Please select 1-9.")

    def lesson_project_overview(self):
        """Lesson 1: Project Overview"""
        print("\n" + "="*70)
        print("LESSON 1: PROJECT OVERVIEW")
        print("="*70 + "\n")

        print("🎵 WHAT IS A PROJECT?")
        print("-" * 70)
        print("A Project is the TOP-LEVEL container in Maschine.")
        print("Think of it as your entire song or production session.\n")

        print("A Project contains:")
        print("  • 8 Groups (A-H)")
        print("  • All Patterns for those Groups")
        print("  • All Scenes (up to 64)")
        print("  • Global settings (tempo, swing, time signature)")
        print("  • Master effects and routing")
        print("  • ALL audio, MIDI, and automation data\n")

        print("💡 KEY CONCEPT:")
        print("When you save a Project, you're saving EVERYTHING.")
        print("It's like saving a complete snapshot of your session.\n")

        # Create example project
        project = Project(name="My First Song", tempo=128.0)
        print("📝 EXAMPLE PROJECT:")
        print(project)
        print()
        print("Project Info:")
        for key, value in project.get_info().items():
            print(f"  {key}: {value}")

        print("\n" + "-" * 70)
        print("🎯 MENTAL MODEL:")
        print("-" * 70)
        print("""
        PROJECT
        ├── Global Settings (tempo, swing)
        ├── Groups [A-H] (8 total)
        │   └── (each contains Sounds and Patterns)
        ├── Scenes (combinations of Patterns)
        └── Master Channel (final mix output)
        """)

        input("\nPress Enter to continue...")
        self.progress["project_overview"] = True

    def lesson_sound_fundamentals(self):
        """Lesson 2: Sound Fundamentals"""
        print("\n" + "="*70)
        print("LESSON 2: SOUND FUNDAMENTALS")
        print("="*70 + "\n")

        print("🔊 WHAT IS A SOUND?")
        print("-" * 70)
        print("A Sound is the BASIC BUILDING BLOCK of all audio in Maschine.")
        print("It's what plays when you hit a pad!\n")

        print("A Sound can be:")
        print("  • A drum sample (kick, snare, hi-hat)")
        print("  • A synthesizer")
        print("  • A recorded audio sample")
        print("  • A bass note, melody, or chord\n")

        print("Each Sound has:")
        print("  • Volume, Pan, Pitch controls")
        print("  • An envelope (ADSR - Attack, Decay, Sustain, Release)")
        print("  • Effect plug-ins (reverb, delay, EQ, etc.)")
        print("  • A color for visual organization")
        print("  • Assignment to ONE of 16 pads\n")

        # Create example sounds
        kick = Sound.create_drum_sound("Kick", "kick")
        snare = Sound.create_drum_sound("Snare", "snare")
        hihat = Sound.create_drum_sound("Hi-Hat", "hihat")

        print("📝 EXAMPLE SOUNDS:")
        print("-" * 70)
        for i, sound in enumerate([kick, snare, hihat]):
            sound.pad_index = i
            print(f"\n{sound}")
            print("  Properties:")
            for key, value in sound.get_info().items():
                print(f"    {key}: {value}")

        print("\n" + "-" * 70)
        print("🎯 KEY CONCEPT - The Pad Relationship:")
        print("-" * 70)
        print("""
        16 PADS (4x4 grid on MK3)
        ↕
        16 SOUND SLOTS (in each Group)

        Pad 1  → Sound Slot 1  (e.g., Kick drum)
        Pad 2  → Sound Slot 2  (e.g., Snare)
        Pad 3  → Sound Slot 3  (e.g., Hi-hat)
        ...
        Pad 16 → Sound Slot 16 (e.g., Percussion)

        When you press Pad 5, Sound 5 plays!
        """)

        print("\n💡 IMPORTANT:")
        print("Each Sound is INDEPENDENT - has its own:")
        print("  • Volume and effects")
        print("  • Sample or synth engine")
        print("  • MIDI note assignment")

        input("\nPress Enter to continue...")
        self.progress["sound_fundamentals"] = True

    def lesson_groups_explained(self):
        """Lesson 3: Groups Explained"""
        print("\n" + "="*70)
        print("LESSON 3: GROUPS EXPLAINED")
        print("="*70 + "\n")

        print("🎛️ WHAT IS A GROUP?")
        print("-" * 70)
        print("A Group is a CONTAINER for 16 Sounds.")
        print("Think of it as an instrument track or drum kit.\n")

        print("Maschine has 8 Groups (A-H), and each Group contains:")
        print("  • 16 Sound slots (mapped to the 16 pads)")
        print("  • Its own Patterns (sequences)")
        print("  • Group-level effects (applied to all Sounds in the Group)")
        print("  • Volume, Pan, Mute, Solo controls")
        print("  • A color for visual organization\n")

        print("💡 MENTAL MODEL - Groups as Instruments:")
        print("-" * 70)
        print("  Group A: Drums (kick, snare, hats, etc.)")
        print("  Group B: Bass (different bass notes on pads)")
        print("  Group C: Synth Lead (melody notes)")
        print("  Group D: Pads/Strings (chords)")
        print("  Group E: Percussion (shakers, tambourine)")
        print("  Group F: FX (risers, impacts, sweeps)")
        print("  Group G: Vocals (samples)")
        print("  Group H: (empty, ready for more)\n")

        # Create example group
        group = Group(name="Drum Kit", index=0)

        # Add some drum sounds
        kick = Sound.create_drum_sound("Kick", "kick")
        snare = Sound.create_drum_sound("Snare", "snare")
        hihat = Sound.create_drum_sound("Hi-Hat", "hihat")
        clap = Sound.create_drum_sound("Clap", "clap")

        group.add_sound(kick, 0)
        group.add_sound(snare, 1)
        group.add_sound(hihat, 2)
        group.add_sound(clap, 3)

        print("📝 EXAMPLE GROUP:")
        print("-" * 70)
        print(group)
        print("\nGroup Info:")
        for key, value in group.get_info().items():
            print(f"  {key}: {value}")

        print("\nSounds in this Group:")
        for i, sound in enumerate(group.sounds[:4]):
            if sound:
                print(f"  Pad {i+1}: {sound.name} ({sound.sound_type})")
        print(f"  Pads 5-16: (empty)")

        print("\n" + "-" * 70)
        print("🎯 THE GROUP HIERARCHY:")
        print("-" * 70)
        print("""
        GROUP (Container)
        │
        ├── Sound 1  ← Pad 1
        ├── Sound 2  ← Pad 2
        ├── Sound 3  ← Pad 3
        ├── ...
        └── Sound 16 ← Pad 16

        PLUS:
        ├── Patterns (sequences for this Group)
        └── Group Effects (reverb, compression, etc.)
        """)

        print("\n💡 KEY INSIGHT:")
        print("When you switch Groups (press GROUP buttons A-H),")
        print("the same 16 pads now trigger DIFFERENT sounds!")
        print("\nGroup A Pad 1 = Kick")
        print("Group B Pad 1 = Bass Note C1")
        print("Group C Pad 1 = Synth Note C3")

        input("\nPress Enter to continue...")
        self.progress["groups_explained"] = True

    def lesson_patterns_and_events(self):
        """Lesson 4: Patterns and Events"""
        print("\n" + "="*70)
        print("LESSON 4: PATTERNS & EVENTS")
        print("="*70 + "\n")

        print("🎹 WHAT IS A PATTERN?")
        print("-" * 70)
        print("A Pattern is a MIDI SEQUENCE that plays Sounds from a Group.")
        print("It's like a drum beat, bass line, or melody sequence.\n")

        print("Each Pattern contains:")
        print("  • Events (the individual notes/hits)")
        print("  • Length (in bars, e.g., 1 bar, 4 bars)")
        print("  • MIDI note data, velocity, and timing")
        print("  • Automation data\n")

        print("🎵 WHAT IS AN EVENT?")
        print("-" * 70)
        print("An Event is ONE NOTE or DRUM HIT in a Pattern.")
        print("\nEach Event has:")
        print("  • Time (when it plays, e.g., beat 1, beat 2.5)")
        print("  • Pad/Sound (which Sound to trigger)")
        print("  • Velocity (how hard, 0-127 or 0.0-1.0)")
        print("  • Duration (how long to hold)\n")

        # Create example pattern
        pattern = Pattern.create_basic_beat()

        print("📝 EXAMPLE: Basic 4/4 Beat Pattern")
        print("-" * 70)
        print(pattern)
        print("\nPattern Info:")
        for key, value in pattern.get_info().items():
            print(f"  {key}: {value}")

        print("\n" + "-" * 70)
        print("EVENTS IN THIS PATTERN:")
        print("-" * 70)
        print("\nBeat | Pad | Sound   | Velocity | Visual")
        print("-----|-----|---------|----------|-------")

        # Visualize the pattern
        for time, pad, vel, dur in sorted(pattern.events):
            beat = time + 1  # Convert to 1-indexed
            sound_names = ["Kick", "Snare", "Hi-hat"]
            sound = sound_names[pad] if pad < 3 else f"Pad {pad+1}"
            vel_pct = int(vel * 100)
            visual = "●" * int(vel * 5)
            print(f" {beat:3.1f}  |  {pad+1:2d}  | {sound:7s} |   {vel_pct:3d}%   | {visual}")

        print("\n" + "-" * 70)
        print("🎯 VISUAL REPRESENTATION:")
        print("-" * 70)
        print("""
        Beat:  1    2    3    4
               |    |    |    |
        Kick:  ●---------●---------
        Snare:      ●---------●----
        HH:    ●-●-●-●-●-●-●-●----

        Legend: ● = Event (note hit)
        """)

        print("\n💡 KEY CONCEPTS:")
        print("-" * 70)
        print("1. Each GROUP can have MULTIPLE Patterns")
        print("   Example: Pattern 1 = Verse beat")
        print("            Pattern 2 = Chorus beat")
        print("            Pattern 3 = Fill")
        print()
        print("2. Patterns BELONG to their Group")
        print("   Group A patterns play Group A sounds")
        print("   Group B patterns play Group B sounds")
        print()
        print("3. You can have up to 64 Patterns per Group!")
        print("   Organized in 4 banks of 16 patterns each")

        input("\nPress Enter to continue...")
        self.progress["patterns_and_events"] = True

    def lesson_scenes_composition(self):
        """Lesson 5: Scenes - Combining Patterns"""
        print("\n" + "="*70)
        print("LESSON 5: SCENES - COMBINING PATTERNS")
        print("="*70 + "\n")

        print("🎬 WHAT IS A SCENE?")
        print("-" * 70)
        print("A Scene is a SNAPSHOT that defines which Pattern plays")
        print("in which Group at the same time.\n")

        print("Think of Scenes as:")
        print("  • Different sections of your song (Intro, Verse, Chorus)")
        print("  • Musical 'moments' or 'states'")
        print("  • Combinations of patterns playing together\n")

        print("📋 SCENE STRUCTURE:")
        print("-" * 70)
        print("Each Scene assigns ONE Pattern to each of the 8 Groups:\n")
        print("  Group A → Pattern 2")
        print("  Group B → Pattern 1")
        print("  Group C → (empty - silent)")
        print("  Group D → Pattern 1")
        print("  Group E → (empty)")
        print("  Group F → (empty)")
        print("  Group G → (empty)")
        print("  Group H → (empty)\n")

        # Create example scenes
        intro_scene = Scene(name="Intro", index=0)
        intro_scene.assign_pattern(0, 0)  # Group A plays Pattern 1

        verse_scene = Scene(name="Verse", index=1)
        verse_scene.assign_pattern(0, 0)  # Group A (drums)
        verse_scene.assign_pattern(1, 0)  # Group B (bass)

        chorus_scene = Scene(name="Chorus", index=2)
        chorus_scene.assign_pattern(0, 1)  # Group A (drums - different pattern)
        chorus_scene.assign_pattern(1, 0)  # Group B (bass)
        chorus_scene.assign_pattern(2, 0)  # Group C (synth)

        print("📝 EXAMPLE SCENES:")
        print("-" * 70)

        for scene in [intro_scene, verse_scene, chorus_scene]:
            print(f"\n{scene}")
            print("  Active Groups:")
            for group_idx in scene.get_active_groups():
                pattern_idx = scene.get_pattern_for_group(group_idx)
                group_letter = chr(65 + group_idx)
                print(f"    Group {group_letter} → Pattern {pattern_idx + 1}")

        print("\n" + "-" * 70)
        print("🎯 MENTAL MODEL - Scenes as Song Sections:")
        print("-" * 70)
        print("""
        SCENE 1: "Intro"
        ├── Group A (Drums) → Pattern 1 (Simple beat)
        └── Groups B-H → (silent)

        SCENE 2: "Verse"
        ├── Group A (Drums) → Pattern 1
        ├── Group B (Bass) → Pattern 1
        └── Groups C-H → (silent)

        SCENE 3: "Chorus"
        ├── Group A (Drums) → Pattern 2 (Fuller beat)
        ├── Group B (Bass) → Pattern 1
        ├── Group C (Synth) → Pattern 1 (Chords)
        └── Groups D-H → (silent)

        SCENE 4: "Bridge"
        ├── Group A (Drums) → Pattern 3 (Breakdown)
        ├── Group C (Synth) → Pattern 2 (Lead melody)
        └── Groups B,D-H → (silent)
        """)

        print("\n💡 KEY INSIGHTS:")
        print("-" * 70)
        print("1. Scenes work in IDEAS VIEW")
        print("   → For experimenting and composing")
        print("   → No fixed timeline, just trigger scenes manually")
        print()
        print("2. ONE Scene can use patterns from MULTIPLE Groups")
        print("   → Creates layered, complex music")
        print()
        print("3. You can have up to 64 Scenes per Project")
        print("   → Enough for complete song arrangements")
        print()
        print("4. Changing a Scene affects ALL Sections that use it")
        print("   → Edit once, update everywhere!")

        input("\nPress Enter to continue...")
        self.progress["scenes_composition"] = True

    def lesson_arranger_workflow(self):
        """Lesson 6: Arranger Workflow"""
        print("\n" + "="*70)
        print("LESSON 6: ARRANGER WORKFLOW - BUILDING A SONG")
        print("="*70 + "\n")

        print("🎼 IDEAS VIEW vs ARRANGER VIEW")
        print("-" * 70)
        print("\nMaschine has TWO main views for different workflows:\n")

        print("💡 IDEAS VIEW (Song View/Pad Mode):")
        print("  • For CREATING and EXPERIMENTING")
        print("  • Trigger Scenes manually with pads")
        print("  • No fixed timeline")
        print("  • Perfect for jamming and composing")
        print("  • Build your Patterns and Scenes here\n")

        print("🎬 ARRANGER VIEW:")
        print("  • For ARRANGING and FINISHING")
        print("  • Timeline-based arrangement")
        print("  • Place Sections (references to Scenes) on timeline")
        print("  • Linear song structure (Intro → Verse → Chorus → etc.)")
        print("  • Export final audio from here\n")

        print("=" * 70)
        print("SECTIONS vs SCENES - The Key Difference!")
        print("=" * 70)
        print()
        print("🎵 SCENE:")
        print("  • The actual musical content")
        print("  • Defines which Patterns play")
        print("  • Created in Ideas View")
        print("  • Reusable!")
        print()
        print("📍 SECTION:")
        print("  • A REFERENCE to a Scene")
        print("  • Placed on the Arranger timeline")
        print("  • Defines WHEN and HOW LONG a Scene plays")
        print("  • One Scene can be used in multiple Sections\n")

        print("💡 Think of it like this:")
        print("  Scene = A recipe")
        print("  Section = Using that recipe at a specific meal time\n")

        print("-" * 70)
        print("📝 EXAMPLE ARRANGEMENT:")
        print("-" * 70)
        print("""
        ARRANGER TIMELINE (Bars):

        0    4    8    12   16   20   24   28   32
        |----|----|----|----|----|----|----|----|

        Section 1: "Intro"   (Scene 1) [Bars 1-4]
        Section 2: "Verse"   (Scene 2) [Bars 5-12]
        Section 3: "Chorus"  (Scene 3) [Bars 13-20]
        Section 4: "Verse"   (Scene 2) [Bars 21-28]  ← Same Scene again!
        Section 5: "Outro"   (Scene 4) [Bars 29-32]

        Notice: Scene 2 (Verse) is used TWICE!
        If you edit Scene 2, both Sections update automatically.
        """)

        print("\n" + "=" * 70)
        print("🎯 THE COMPLETE WORKFLOW:")
        print("=" * 70)
        print("""
        STEP 1: IDEAS VIEW
        ├── Load Sounds into Groups
        ├── Create Patterns (drum beats, melodies, bass lines)
        ├── Combine Patterns into Scenes
        └── Jam and experiment!

        STEP 2: ARRANGER VIEW
        ├── Place Sections on timeline (references to Scenes)
        ├── Arrange song structure (Intro, Verse, Chorus, etc.)
        ├── Adjust Section lengths
        ├── Add automation
        └── Export final audio
        """)

        print("\n💡 BENEFITS OF THIS SYSTEM:")
        print("-" * 70)
        print("✓ Non-destructive editing")
        print("  → Change a Scene, all Sections update")
        print()
        print("✓ Flexible arrangement")
        print("  → Reuse Scenes multiple times")
        print("  → Easy to restructure your song")
        print()
        print("✓ Separate creation from arrangement")
        print("  → Ideas View: Focus on WHAT to play")
        print("  → Arranger View: Focus on WHEN to play it")

        input("\nPress Enter to continue...")
        self.progress["arranger_workflow"] = True

    def lesson_complete_hierarchy(self):
        """Lesson 7: Complete Hierarchy - Putting It All Together"""
        print("\n" + "="*70)
        print("LESSON 7: THE COMPLETE HIERARCHY")
        print("="*70 + "\n")

        print("🎯 THE BIG PICTURE - How Everything Connects")
        print("-" * 70)
        print()

        print("""
        PROJECT (Top Level - The Complete Song)
        │
        ├─── GLOBAL SETTINGS
        │    ├── Tempo (BPM)
        │    ├── Swing
        │    └── Time Signature
        │
        ├─── GROUPS [A-H] (8 Groups Total)
        │    │
        │    ├── GROUP A (e.g., "Drums")
        │    │   ├── SOUNDS [1-16] (mapped to 16 pads)
        │    │   │   ├── Sound 1: "Kick" ← Pad 1
        │    │   │   ├── Sound 2: "Snare" ← Pad 2
        │    │   │   ├── Sound 3: "Hi-hat" ← Pad 3
        │    │   │   └── ... Sounds 4-16
        │    │   │
        │    │   ├── PATTERNS (sequences for this Group)
        │    │   │   ├── Pattern 1: "Verse Beat"
        │    │   │   │   └── EVENTS (individual note hits)
        │    │   │   │       ├── Event: Beat 1, Pad 1, Velocity 90%
        │    │   │   │       ├── Event: Beat 2, Pad 2, Velocity 85%
        │    │   │   │       └── ... more events
        │    │   │   ├── Pattern 2: "Chorus Beat"
        │    │   │   └── ... more patterns
        │    │   │
        │    │   └── GROUP EFFECTS
        │    │       ├── Compressor
        │    │       └── EQ
        │    │
        │    ├── GROUP B (e.g., "Bass")
        │    ├── GROUP C (e.g., "Synth")
        │    └── ... Groups D-H
        │
        ├─── SCENES (combinations of Patterns)
        │    │
        │    ├── Scene 1: "Intro"
        │    │   ├── Group A → Pattern 1
        │    │   └── Groups B-H → (silent)
        │    │
        │    ├── Scene 2: "Verse"
        │    │   ├── Group A → Pattern 1
        │    │   ├── Group B → Pattern 1
        │    │   └── Groups C-H → (silent)
        │    │
        │    └── ... more scenes
        │
        ├─── ARRANGER (timeline arrangement)
        │    │
        │    └── SECTIONS (references to Scenes on timeline)
        │        ├── Section 1: Bars 1-4   → Scene 1 (Intro)
        │        ├── Section 2: Bars 5-12  → Scene 2 (Verse)
        │        ├── Section 3: Bars 13-20 → Scene 3 (Chorus)
        │        └── ... more sections
        │
        └─── MASTER CHANNEL
             └── Master Effects (final mix processing)
                 ├── Limiter
                 └── Reverb
        """)

        print("\n" + "=" * 70)
        print("🔑 KEY RELATIONSHIPS:")
        print("=" * 70)
        print()

        print("1. VERTICAL ORGANIZATION (Sound Flow):")
        print("   Sounds → Groups → Master → Audio Output")
        print("   Each level can have effects\n")

        print("2. HORIZONTAL ORGANIZATION (Time/Patterns):")
        print("   Events → Patterns → Scenes → Sections")
        print("   How music unfolds over time\n")

        print("3. THE PAD CONNECTION:")
        print("   16 Pads = 16 Sounds per Group")
        print("   Change Group (A→B→C) = Different 16 Sounds\n")

        print("4. SCENES AS COMBINATIONS:")
        print("   Scene = Snapshot of which Pattern plays in each Group")
        print("   8 Groups × many Patterns = endless combinations\n")

        print("5. SECTIONS AS TIMELINE:")
        print("   Section = Reference to a Scene + Time position + Length")
        print("   Reuse Scenes multiple times in arrangement\n")

        print("=" * 70)
        print("💡 WORKFLOW SUMMARY:")
        print("=" * 70)
        print("""
        1. Load SOUNDS into GROUPS
           ↓
        2. Create PATTERNS using those Sounds
           ↓
        3. Combine Patterns into SCENES
           ↓
        4. Arrange Scenes into SECTIONS on timeline
           ↓
        5. Mix and add EFFECTS at Sound/Group/Master levels
           ↓
        6. Export final audio from PROJECT
        """)

        print("\n" + "=" * 70)
        print("🎮 TWO VIEWS, ONE WORKFLOW:")
        print("=" * 70)
        print()
        print("IDEAS VIEW (Creation):")
        print("  → Build Groups, Sounds, Patterns, Scenes")
        print("  → Experiment and jam")
        print("  → Trigger Scenes with pads")
        print()
        print("ARRANGER VIEW (Arrangement):")
        print("  → Place Sections on timeline")
        print("  → Structure your song")
        print("  → Automation and final mix")
        print("  → Export")

        print("\n" + "=" * 70)
        print("🏆 CONGRATULATIONS!")
        print("=" * 70)
        print("\nYou now understand the complete Maschine MK3 mental model!")
        print("\nYou've learned:")
        print("  ✓ The object hierarchy (Project → Group → Sound)")
        print("  ✓ Pattern system (Events → Patterns)")
        print("  ✓ Scene composition (Patterns → Scenes)")
        print("  ✓ Arrangement workflow (Scenes → Sections)")
        print("  ✓ The relationship between Ideas View and Arranger View")

        input("\nPress Enter to return to menu...")
        self.progress["complete_hierarchy"] = True

    def take_quiz(self):
        """Interactive quiz to test understanding"""
        print("\n" + "="*70)
        print("KNOWLEDGE CHECK QUIZ")
        print("="*70 + "\n")

        questions = [
            {
                "question": "What is the top-level container in Maschine?",
                "options": ["A. Group", "B. Scene", "C. Project", "D. Pattern"],
                "answer": "C",
                "explanation": "A Project contains everything: Groups, Patterns, Scenes, and all settings."
            },
            {
                "question": "How many Sound slots does each Group have?",
                "options": ["A. 8", "B. 16", "C. 32", "D. 64"],
                "answer": "B",
                "explanation": "Each Group has 16 Sound slots, mapped to the 16 pads on the MK3."
            },
            {
                "question": "What is an Event?",
                "options": [
                    "A. A group of patterns",
                    "B. A single note or drum hit in a pattern",
                    "C. A combination of scenes",
                    "D. A type of effect"
                ],
                "answer": "B",
                "explanation": "An Event is a single note or drum hit with timing, velocity, and duration."
            },
            {
                "question": "What does a Scene define?",
                "options": [
                    "A. Which sounds are loaded",
                    "B. The tempo of the project",
                    "C. Which pattern plays in each group",
                    "D. The length of the song"
                ],
                "answer": "C",
                "explanation": "A Scene is a snapshot defining which Pattern plays in which Group simultaneously."
            },
            {
                "question": "What's the difference between a Scene and a Section?",
                "options": [
                    "A. They're the same thing",
                    "B. A Section is a reference to a Scene on the timeline",
                    "C. A Scene is bigger than a Section",
                    "D. Sections can only be 4 bars long"
                ],
                "answer": "B",
                "explanation": "A Section references a Scene and places it on the Arranger timeline with a specific length."
            },
            {
                "question": "Where do you create and experiment with Patterns and Scenes?",
                "options": [
                    "A. Arranger View",
                    "B. Browser",
                    "C. Ideas View",
                    "D. Master Channel"
                ],
                "answer": "C",
                "explanation": "Ideas View is for creating and experimenting. Arranger View is for timeline arrangement."
            },
            {
                "question": "How many Groups can a Maschine Project have?",
                "options": ["A. 4", "B. 8", "C. 16", "D. Unlimited"],
                "answer": "B",
                "explanation": "A Project has 8 Groups, labeled A through H."
            },
            {
                "question": "What happens when you change a Scene that's used in multiple Sections?",
                "options": [
                    "A. Only the first Section changes",
                    "B. You get an error",
                    "C. All Sections using that Scene update",
                    "D. You have to update each Section manually"
                ],
                "answer": "C",
                "explanation": "Sections are references, so changing a Scene updates all Sections that use it!"
            }
        ]

        score = 0
        for i, q in enumerate(questions, 1):
            print(f"\nQuestion {i}/{len(questions)}:")
            print("-" * 70)
            print(q["question"])
            print()
            for option in q["options"]:
                print(f"  {option}")
            print()

            answer = input("Your answer (A/B/C/D): ").strip().upper()

            if answer == q["answer"]:
                print("\n✓ Correct!")
                score += 1
            else:
                print(f"\n✗ Incorrect. The answer is {q['answer']}.")

            print(f"Explanation: {q['explanation']}")
            input("\nPress Enter for next question...")

        print("\n" + "="*70)
        print(f"QUIZ COMPLETE! Your score: {score}/{len(questions)}")
        print("="*70)

        if score == len(questions):
            print("\n🏆 Perfect score! You've mastered the mental model!")
        elif score >= len(questions) * 0.75:
            print("\n🎉 Great job! You understand most concepts well.")
        elif score >= len(questions) * 0.5:
            print("\n👍 Good effort! Review the lessons for better understanding.")
        else:
            print("\n📚 Keep learning! Review the lessons and try again.")

        input("\nPress Enter to return to menu...")


def main():
    """Run the mental model tutorial"""
    tutorial = MentalModelTutorial()
    tutorial.start()


if __name__ == "__main__":
    main()
