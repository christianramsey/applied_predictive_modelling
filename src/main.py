#!/usr/bin/env python3
"""
Maschine Master - Interactive Learning Game for Maschine MK3
Main entry point for the learning system
"""

import sys
import os
from colorama import init, Fore, Back, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from tutorials.mental_model import MentalModelTutorial
from tutorials.hierarchy_visualizer import HierarchyVisualizer
from tutorials.concept_quiz import ConceptQuiz
from tutorials.workflow_simulator import WorkflowSimulator


class MaschineMaster:
    """
    Main launcher for the Maschine MK3 Interactive Learning Game.

    A comprehensive learning system that teaches the mental models,
    object hierarchy, and workflows of Native Instruments Maschine MK3.
    """

    def __init__(self):
        self.user_name = None
        self.progress = {
            "tutorial_completed": False,
            "visualizer_used": False,
            "quiz_taken": False,
            "scenarios_completed": 0
        }

    def start(self):
        """Start the learning game"""
        self.show_welcome_screen()
        self.get_user_info()
        self.show_main_menu()

    def show_welcome_screen(self):
        """Display welcome screen with ASCII art"""
        print("\n" + "="*70)
        print(Fore.CYAN + Style.BRIGHT + """
        ███╗   ███╗ █████╗ ███████╗ ██████╗██╗  ██╗██╗███╗   ██╗███████╗
        ████╗ ████║██╔══██╗██╔════╝██╔════╝██║  ██║██║████╗  ██║██╔════╝
        ██╔████╔██║███████║███████╗██║     ███████║██║██╔██╗ ██║█████╗
        ██║╚██╔╝██║██╔══██║╚════██║██║     ██╔══██║██║██║╚██╗██║██╔══╝
        ██║ ╚═╝ ██║██║  ██║███████║╚██████╗██║  ██║██║██║ ╚████║███████╗
        ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚══════╝
        """)
        print(Fore.YELLOW + Style.BRIGHT + """
                        M A S T E R   M K 3
                    Interactive Learning Game
        """)
        print("="*70 + Style.RESET_ALL)
        print()
        print(Fore.WHITE + "Welcome to the ultimate Maschine MK3 learning experience!")
        print()
        print("This interactive game will teach you:")
        print(Fore.GREEN + "  ✓ The mental models behind Maschine's workflow")
        print("  ✓ How Projects, Groups, Sounds, Patterns, and Scenes relate")
        print("  ✓ The complete object hierarchy")
        print("  ✓ Real-world production workflows")
        print("  ✓ Ideas View vs Arranger View")
        print(Style.RESET_ALL)
        print("\n" + "="*70)

    def get_user_info(self):
        """Get user information"""
        print()
        self.user_name = input("What's your name? ").strip()
        if not self.user_name:
            self.user_name = "Producer"

        print(f"\n{Fore.CYAN}Great to meet you, {self.user_name}!{Style.RESET_ALL}")
        print("\nLet's begin your journey to mastering the Maschine MK3!\n")
        input("Press Enter to continue...")

    def show_main_menu(self):
        """Display the main game menu"""
        while True:
            print("\n" + "="*70)
            print(Fore.CYAN + Style.BRIGHT + f"  MASCHINE MASTER - Main Menu")
            print(f"  Welcome, {self.user_name}!")
            print(Style.RESET_ALL + "="*70)

            print(Fore.YELLOW + "\n📚 LEARNING MODULES:" + Style.RESET_ALL)
            print("  1. Mental Model Tutorial - Deep dive into MK3 concepts")
            print("  2. Hierarchy Visualizer - Explore object relationships")
            print("  3. Concept Quiz - Test your knowledge")
            print("  4. Workflow Simulator - Practice real scenarios")

            print(Fore.YELLOW + "\n🎮 QUICK ACCESS:" + Style.RESET_ALL)
            print("  5. Recommended Learning Path")
            print("  6. View Your Progress")

            print(Fore.YELLOW + "\n⚙️  OTHER:" + Style.RESET_ALL)
            print("  7. About This Game")
            print("  8. Exit")

            choice = input("\n" + Fore.CYAN + "Select option (1-8): " + Style.RESET_ALL).strip()

            if choice == "1":
                self.launch_tutorial()
            elif choice == "2":
                self.launch_visualizer()
            elif choice == "3":
                self.launch_quiz()
            elif choice == "4":
                self.launch_simulator()
            elif choice == "5":
                self.show_learning_path()
            elif choice == "6":
                self.show_progress()
            elif choice == "7":
                self.show_about()
            elif choice == "8":
                self.exit_game()
                break
            else:
                print(Fore.RED + "\nInvalid choice. Please select 1-8." + Style.RESET_ALL)

    def launch_tutorial(self):
        """Launch the mental model tutorial"""
        print(Fore.CYAN + "\nLaunching Mental Model Tutorial..." + Style.RESET_ALL)
        tutorial = MentalModelTutorial()
        tutorial.start()
        self.progress["tutorial_completed"] = True

    def launch_visualizer(self):
        """Launch the hierarchy visualizer"""
        print(Fore.CYAN + "\nLaunching Hierarchy Visualizer..." + Style.RESET_ALL)
        visualizer = HierarchyVisualizer()
        visualizer.start()
        self.progress["visualizer_used"] = True

    def launch_quiz(self):
        """Launch the concept quiz"""
        print(Fore.CYAN + "\nLaunching Concept Quiz..." + Style.RESET_ALL)
        quiz = ConceptQuiz()
        quiz.start()
        self.progress["quiz_taken"] = True

    def launch_simulator(self):
        """Launch the workflow simulator"""
        print(Fore.CYAN + "\nLaunching Workflow Simulator..." + Style.RESET_ALL)
        simulator = WorkflowSimulator()
        simulator.start()
        # Update progress based on completed scenarios
        # (In real implementation, would track this properly)
        self.progress["scenarios_completed"] = len(simulator.scenarios_completed)

    def show_learning_path(self):
        """Show recommended learning path"""
        print("\n" + "="*70)
        print(Fore.CYAN + Style.BRIGHT + "RECOMMENDED LEARNING PATH")
        print(Style.RESET_ALL + "="*70)
        print()

        path = [
            {
                "step": 1,
                "title": "Mental Model Tutorial - Lessons 1-3",
                "description": "Learn Project, Sound, and Group fundamentals",
                "duration": "15 minutes",
                "module": "Mental Model Tutorial"
            },
            {
                "step": 2,
                "title": "Hierarchy Visualizer - Project & Group Levels",
                "description": "Explore the object hierarchy interactively",
                "duration": "10 minutes",
                "module": "Hierarchy Visualizer"
            },
            {
                "step": 3,
                "title": "Mental Model Tutorial - Lessons 4-5",
                "description": "Learn Patterns and Scenes",
                "duration": "15 minutes",
                "module": "Mental Model Tutorial"
            },
            {
                "step": 4,
                "title": "Workflow Simulator - Scenarios 1-2",
                "description": "Practice building a drum kit and creating beats",
                "duration": "20 minutes",
                "module": "Workflow Simulator"
            },
            {
                "step": 5,
                "title": "Concept Quiz - Beginner Level",
                "description": "Test your understanding of basics",
                "duration": "5 minutes",
                "module": "Concept Quiz"
            },
            {
                "step": 6,
                "title": "Mental Model Tutorial - Lessons 6-7",
                "description": "Learn Arranger workflow and complete hierarchy",
                "duration": "15 minutes",
                "module": "Mental Model Tutorial"
            },
            {
                "step": 7,
                "title": "Workflow Simulator - Scenarios 3-5",
                "description": "Practice scenes, arrangement, and multi-track setup",
                "duration": "30 minutes",
                "module": "Workflow Simulator"
            },
            {
                "step": 8,
                "title": "Concept Quiz - Complete Quiz",
                "description": "Final knowledge check across all topics",
                "duration": "10 minutes",
                "module": "Concept Quiz"
            },
        ]

        print(Fore.YELLOW + "Follow this path for optimal learning:" + Style.RESET_ALL)
        print()

        total_time = 0
        for item in path:
            print(Fore.CYAN + f"Step {item['step']}: {item['title']}" + Style.RESET_ALL)
            print(f"  Module: {item['module']}")
            print(f"  Description: {item['description']}")
            print(f"  Duration: {item['duration']}")
            print()

            # Extract minutes
            minutes = int(item['duration'].split()[0])
            total_time += minutes

        print("-" * 70)
        print(Fore.GREEN + f"Total estimated time: {total_time} minutes ({total_time // 60}h {total_time % 60}m)")
        print(Style.RESET_ALL)
        print("\n💡 TIP: Take breaks between sessions for better retention!")

        input("\nPress Enter to return to menu...")

    def show_progress(self):
        """Show user's learning progress"""
        print("\n" + "="*70)
        print(Fore.CYAN + Style.BRIGHT + f"{self.user_name}'S LEARNING PROGRESS")
        print(Style.RESET_ALL + "="*70)
        print()

        completed = 0
        total = 4

        print("📊 MODULE COMPLETION:")
        print("-" * 70)

        # Tutorial
        status = Fore.GREEN + "✓ Completed" if self.progress["tutorial_completed"] else Fore.YELLOW + "○ Not started"
        print(f"  Mental Model Tutorial:    {status}{Style.RESET_ALL}")
        if self.progress["tutorial_completed"]:
            completed += 1

        # Visualizer
        status = Fore.GREEN + "✓ Used" if self.progress["visualizer_used"] else Fore.YELLOW + "○ Not used"
        print(f"  Hierarchy Visualizer:     {status}{Style.RESET_ALL}")
        if self.progress["visualizer_used"]:
            completed += 1

        # Quiz
        status = Fore.GREEN + "✓ Taken" if self.progress["quiz_taken"] else Fore.YELLOW + "○ Not taken"
        print(f"  Concept Quiz:             {status}{Style.RESET_ALL}")
        if self.progress["quiz_taken"]:
            completed += 1

        # Simulator
        scenarios = self.progress["scenarios_completed"]
        status = Fore.GREEN + f"✓ {scenarios}/5 scenarios" if scenarios > 0 else Fore.YELLOW + "○ Not started"
        print(f"  Workflow Simulator:       {status}{Style.RESET_ALL}")
        if scenarios > 0:
            completed += 1

        # Overall progress
        print()
        print("-" * 70)
        percentage = (completed / total * 100)
        print(f"Overall Completion: {completed}/{total} modules ({percentage:.0f}%)")

        # Progress bar
        bar_length = 40
        filled = int(bar_length * percentage / 100)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"[{bar}] {percentage:.0f}%")

        print()
        if percentage == 100:
            print(Fore.GREEN + Style.BRIGHT + "🏆 Congratulations! You've completed all modules!")
            print("You're now ready to master the Maschine MK3!" + Style.RESET_ALL)
        elif percentage >= 75:
            print(Fore.CYAN + "🌟 Great progress! You're almost there!")
        elif percentage >= 50:
            print(Fore.CYAN + "👍 Good work! Keep going!")
        elif percentage >= 25:
            print(Fore.YELLOW + "📚 You're on your way! Continue learning!")
        else:
            print(Fore.YELLOW + "🌱 Just getting started! Follow the learning path!")

        input("\n" + Style.RESET_ALL + "Press Enter to return to menu...")

    def show_about(self):
        """Show information about the game"""
        print("\n" + "="*70)
        print(Fore.CYAN + Style.BRIGHT + "ABOUT MASCHINE MASTER")
        print(Style.RESET_ALL + "="*70)
        print()

        print(Fore.YELLOW + "🎮 WHAT IS THIS?" + Style.RESET_ALL)
        print("-" * 70)
        print("Maschine Master is an interactive learning game designed to teach")
        print("the mental models and workflows of Native Instruments Maschine MK3.")
        print()
        print("This is NOT a hardware simulator - it's a CONCEPT TRAINER.")
        print("Learn how to THINK about Maschine before touching the hardware!")
        print()

        print(Fore.YELLOW + "📚 WHAT YOU'LL LEARN:" + Style.RESET_ALL)
        print("-" * 70)
        print("  ✓ The complete object hierarchy (Project → Group → Sound)")
        print("  ✓ How Patterns and Events work")
        print("  ✓ Scene composition and arrangement")
        print("  ✓ Ideas View vs Arranger View")
        print("  ✓ Professional production workflows")
        print("  ✓ Multi-track setup and organization")
        print()

        print(Fore.YELLOW + "🎯 LEARNING MODULES:" + Style.RESET_ALL)
        print("-" * 70)
        print("  1. Mental Model Tutorial")
        print("     → 7 comprehensive lessons covering all concepts")
        print("     → Built-in knowledge checks")
        print()
        print("  2. Hierarchy Visualizer")
        print("     → Interactive exploration of object relationships")
        print("     → Visual representations of the hierarchy")
        print()
        print("  3. Concept Quiz")
        print("     → Multiple difficulty levels (Beginner → Advanced)")
        print("     → 15+ questions testing your understanding")
        print()
        print("  4. Workflow Simulator")
        print("     → 5 real-world scenarios")
        print("     → Hands-on practice building projects")
        print()

        print(Fore.YELLOW + "💡 WHY THIS APPROACH?" + Style.RESET_ALL)
        print("-" * 70)
        print("Understanding the MENTAL MODEL is crucial before making music.")
        print("Many users struggle because they don't understand:")
        print("  • How Sounds, Patterns, and Scenes relate")
        print("  • The difference between Groups and Patterns")
        print("  • When to use Ideas View vs Arranger View")
        print()
        print("This game teaches you to THINK like Maschine thinks.")
        print("Once you understand the concepts, the hardware makes perfect sense!")
        print()

        print(Fore.YELLOW + "🏗️ BUILT WITH:" + Style.RESET_ALL)
        print("-" * 70)
        print("  • Python 3.8+")
        print("  • Object-oriented design mimicking Maschine's architecture")
        print("  • Interactive CLI-based learning system")
        print()

        print(Fore.YELLOW + "🎓 WHO IS THIS FOR?" + Style.RESET_ALL)
        print("-" * 70)
        print("  • New Maschine MK3 users")
        print("  • Users struggling to understand the workflow")
        print("  • Anyone wanting to master the mental model")
        print("  • Educators teaching music production")
        print()

        print(Fore.GREEN + "🚀 Ready to become a Maschine Master?" + Style.RESET_ALL)

        input("\nPress Enter to return to menu...")

    def exit_game(self):
        """Exit the game with a farewell message"""
        print("\n" + "="*70)
        print(Fore.CYAN + Style.BRIGHT + f"Thanks for learning with Maschine Master, {self.user_name}!")
        print(Style.RESET_ALL + "="*70)
        print()
        print("🎵 Keep these key concepts in mind:")
        print()
        print(Fore.YELLOW + "  PROJECT" + Style.RESET_ALL + " → The complete song")
        print(Fore.YELLOW + "  GROUP" + Style.RESET_ALL + "   → Container for 16 Sounds")
        print(Fore.YELLOW + "  SOUND" + Style.RESET_ALL + "   → Individual instrument/sample")
        print(Fore.YELLOW + "  PATTERN" + Style.RESET_ALL + " → Sequence of Events")
        print(Fore.YELLOW + "  SCENE" + Style.RESET_ALL + "   → Combination of Patterns")
        print(Fore.YELLOW + "  SECTION" + Style.RESET_ALL + " → Scene reference on timeline")
        print()
        print("💡 Remember:")
        print("  " + Fore.CYAN + "Ideas View" + Style.RESET_ALL + " = Create and experiment")
        print("  " + Fore.CYAN + "Arranger View" + Style.RESET_ALL + " = Arrange and finalize")
        print()
        print(Fore.GREEN + "Now go make some amazing music! 🎶" + Style.RESET_ALL)
        print()
        print("="*70 + "\n")


def main():
    """Main entry point"""
    try:
        game = MaschineMaster()
        game.start()
    except KeyboardInterrupt:
        print("\n\n" + Fore.YELLOW + "Exiting Maschine Master..." + Style.RESET_ALL)
        print("Thanks for learning!\n")
    except Exception as e:
        print(f"\n{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
