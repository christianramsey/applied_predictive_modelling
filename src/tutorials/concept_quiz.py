"""
Concept Quiz - Interactive quiz system for testing MK3 knowledge
"""

import random
from typing import List, Dict


class ConceptQuiz:
    """
    Interactive quiz system for testing understanding of Maschine MK3 concepts.
    Includes multiple question types and progressive difficulty.
    """

    def __init__(self):
        self.score = 0
        self.total_questions = 0
        self.difficulty = "beginner"
        self.question_bank = self._build_question_bank()

    def _build_question_bank(self) -> Dict[str, List[Dict]]:
        """Build comprehensive question bank organized by difficulty"""
        return {
            "beginner": [
                {
                    "question": "What is the top-level container that holds everything in Maschine?",
                    "options": ["A. Group", "B. Scene", "C. Project", "D. Pattern"],
                    "answer": "C",
                    "explanation": "A Project is the top-level container that holds all Groups, Patterns, Scenes, and settings. When you save a .mproj file, you're saving the entire Project."
                },
                {
                    "question": "How many pads does the Maschine MK3 have?",
                    "options": ["A. 8", "B. 12", "C. 16", "D. 32"],
                    "answer": "C",
                    "explanation": "The MK3 has 16 velocity-sensitive RGB pads arranged in a 4x4 grid."
                },
                {
                    "question": "How many Sound slots does each Group have?",
                    "options": ["A. 8", "B. 16", "C. 32", "D. 64"],
                    "answer": "B",
                    "explanation": "Each Group has 16 Sound slots, one for each of the 16 pads on the MK3."
                },
                {
                    "question": "How many Groups can a Project contain?",
                    "options": ["A. 4", "B. 8", "C. 16", "D. Unlimited"],
                    "answer": "B",
                    "explanation": "A Project contains 8 Groups, labeled A through H."
                },
                {
                    "question": "What is a Sound in Maschine?",
                    "options": [
                        "A. A Group of patterns",
                        "B. A drum sample or synth assigned to a pad",
                        "C. A scene combination",
                        "D. An effect plugin"
                    ],
                    "answer": "B",
                    "explanation": "A Sound is the basic building block - a drum sample, synth, or instrument assigned to one of the 16 pads in a Group."
                },
            ],
            "intermediate": [
                {
                    "question": "What is an Event in a Pattern?",
                    "options": [
                        "A. A group of patterns playing together",
                        "B. A single note or drum hit with timing and velocity",
                        "C. A combination of scenes",
                        "D. A type of effect"
                    ],
                    "answer": "B",
                    "explanation": "An Event is a single note or drum hit within a Pattern. It has timing (when it plays), velocity (how hard), pad assignment (which Sound), and duration (how long)."
                },
                {
                    "question": "What does a Scene define?",
                    "options": [
                        "A. Which Sounds are loaded in Groups",
                        "B. The tempo and time signature",
                        "C. Which Pattern plays in each Group simultaneously",
                        "D. The length of the arrangement"
                    ],
                    "answer": "C",
                    "explanation": "A Scene is a snapshot that defines which Pattern plays in each of the 8 Groups at the same time. It's like a musical 'moment' combining multiple patterns."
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
                    "explanation": "Ideas View (also called Song View) is where you create, experiment with, and trigger Patterns and Scenes. It's not timeline-based, allowing free experimentation."
                },
                {
                    "question": "What happens when you switch from Group A to Group B?",
                    "options": [
                        "A. Nothing changes",
                        "B. The tempo changes",
                        "C. The same 16 pads now trigger different Sounds",
                        "D. All patterns stop playing"
                    ],
                    "answer": "C",
                    "explanation": "Each Group has its own 16 Sounds. When you switch Groups, the same physical pads (1-16) now trigger different Sounds from the new Group."
                },
                {
                    "question": "How many Patterns can each Group contain?",
                    "options": ["A. 16", "B. 32", "C. 64", "D. 128"],
                    "answer": "C",
                    "explanation": "Each Group can contain up to 64 Patterns, organized in 4 banks of 16 patterns each. This allows you to create verse beats, chorus beats, fills, variations, etc."
                },
            ],
            "advanced": [
                {
                    "question": "What's the key difference between a Scene and a Section?",
                    "options": [
                        "A. They're the same thing with different names",
                        "B. A Section is a reference to a Scene placed on the Arranger timeline",
                        "C. A Scene is longer than a Section",
                        "D. Sections can only contain one Group"
                    ],
                    "answer": "B",
                    "explanation": "A Scene contains the actual pattern assignments (the content). A Section is a reference to a Scene placed on the Arranger timeline with a specific start time and length."
                },
                {
                    "question": "What happens when you edit a Scene that's used in multiple Sections?",
                    "options": [
                        "A. Only the first Section changes",
                        "B. You get an error message",
                        "C. All Sections referencing that Scene update automatically",
                        "D. You must manually update each Section"
                    ],
                    "answer": "C",
                    "explanation": "Sections are references, not copies. When you edit a Scene, all Sections that reference it update automatically. This makes editing song arrangements very efficient!"
                },
                {
                    "question": "In what order does audio flow through the Maschine signal chain?",
                    "options": [
                        "A. Master → Group → Sound → Output",
                        "B. Sound → Group → Master → Output",
                        "C. Group → Sound → Master → Output",
                        "D. Sound → Master → Group → Output"
                    ],
                    "answer": "B",
                    "explanation": "Audio flows: Sound (with its effects) → Group (with group effects) → Master (with master effects) → Audio Output. Each level can process the audio with effects."
                },
                {
                    "question": "Which view should you use for the initial creative process?",
                    "options": [
                        "A. Arranger View - to see the timeline",
                        "B. Ideas View - to experiment freely",
                        "C. Browser - to find sounds",
                        "D. Mixer View - to set levels"
                    ],
                    "answer": "B",
                    "explanation": "Ideas View is for creation and experimentation. It has no fixed timeline, letting you freely trigger Scenes and build musical ideas. Move to Arranger View when ready to arrange your song."
                },
                {
                    "question": "How many Scenes can a Project contain?",
                    "options": ["A. 16", "B. 32", "C. 64", "D. 128"],
                    "answer": "C",
                    "explanation": "A Project can contain up to 64 Scenes. This is plenty for creating complex arrangements with multiple song sections."
                },
                {
                    "question": "If Group A has Sounds 1-16 and you create a Pattern in Group A, which Sounds can that Pattern trigger?",
                    "options": [
                        "A. Any Sound from any Group",
                        "B. Only Sounds 1-16 from Group A",
                        "C. Only the first 8 Sounds",
                        "D. Sounds from Groups A and B"
                    ],
                    "answer": "B",
                    "explanation": "Patterns belong to their Group and can only trigger Sounds within that Group. A Group A Pattern plays Group A Sounds (1-16). This keeps organization clear."
                },
            ]
        }

    def start(self):
        """Start the quiz system"""
        print("\n" + "="*70)
        print("  MASCHINE MK3 CONCEPT QUIZ")
        print("  Test Your Knowledge!")
        print("="*70 + "\n")

        self.show_main_menu()

    def show_main_menu(self):
        """Display quiz menu"""
        while True:
            print("\n" + "="*70)
            print("CONCEPT QUIZ - Main Menu")
            print("="*70)
            print("\n1. Take Beginner Quiz (5 questions)")
            print("2. Take Intermediate Quiz (5 questions)")
            print("3. Take Advanced Quiz (5 questions)")
            print("4. Take Complete Quiz (All 15 questions)")
            print("5. Random Quick Quiz (5 random questions)")
            print("6. View Your Stats")
            print("7. Exit")

            choice = input("\nSelect option (1-7): ").strip()

            if choice == "1":
                self.take_quiz("beginner", 5)
            elif choice == "2":
                self.take_quiz("intermediate", 5)
            elif choice == "3":
                self.take_quiz("advanced", 5)
            elif choice == "4":
                self.take_complete_quiz()
            elif choice == "5":
                self.take_random_quiz(5)
            elif choice == "6":
                self.view_stats()
            elif choice == "7":
                print("\nThanks for practicing! Keep learning!")
                break
            else:
                print("\nInvalid choice. Please select 1-7.")

    def take_quiz(self, difficulty: str, num_questions: int):
        """Take a quiz at specified difficulty"""
        print(f"\n" + "="*70)
        print(f"{difficulty.upper()} QUIZ")
        print("="*70 + "\n")

        questions = self.question_bank[difficulty][:num_questions]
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

            print(f"\n📖 Explanation: {q['explanation']}")
            input("\nPress Enter for next question...")

        self._show_results(score, len(questions), difficulty)

    def take_complete_quiz(self):
        """Take quiz with questions from all difficulty levels"""
        print("\n" + "="*70)
        print("COMPLETE KNOWLEDGE QUIZ")
        print("="*70 + "\n")

        print("This quiz includes questions from all difficulty levels:")
        print("  • Beginner (5 questions)")
        print("  • Intermediate (5 questions)")
        print("  • Advanced (5 questions)")
        print("\nTotal: 15 questions\n")

        input("Press Enter to begin...")

        all_questions = []
        for difficulty in ["beginner", "intermediate", "advanced"]:
            all_questions.extend([(q, difficulty) for q in self.question_bank[difficulty][:5]])

        score = 0

        for i, (q, diff) in enumerate(all_questions, 1):
            print(f"\n[{diff.upper()}] Question {i}/{len(all_questions)}:")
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

            print(f"\n📖 Explanation: {q['explanation']}")
            input("\nPress Enter for next question...")

        self._show_results(score, len(all_questions), "complete")

    def take_random_quiz(self, num_questions: int):
        """Take a quiz with random questions from all difficulties"""
        print("\n" + "="*70)
        print("RANDOM QUICK QUIZ")
        print("="*70 + "\n")

        all_questions = []
        for difficulty, questions in self.question_bank.items():
            all_questions.extend([(q, difficulty) for q in questions])

        selected = random.sample(all_questions, min(num_questions, len(all_questions)))
        score = 0

        for i, (q, diff) in enumerate(selected, 1):
            print(f"\n[{diff.upper()}] Question {i}/{len(selected)}:")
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

            print(f"\n📖 Explanation: {q['explanation']}")
            input("\nPress Enter for next question...")

        self._show_results(score, len(selected), "random")

    def _show_results(self, score: int, total: int, quiz_type: str):
        """Display quiz results"""
        self.score += score
        self.total_questions += total

        percentage = (score / total * 100) if total > 0 else 0

        print("\n" + "="*70)
        print("QUIZ RESULTS")
        print("="*70)
        print(f"\nQuiz Type: {quiz_type.title()}")
        print(f"Score: {score}/{total} ({percentage:.1f}%)")
        print()

        if percentage == 100:
            print("🏆 Perfect score! You've mastered this topic!")
        elif percentage >= 80:
            print("🎉 Excellent! You have a strong understanding!")
        elif percentage >= 60:
            print("👍 Good job! Review the lessons to improve further.")
        else:
            print("📚 Keep studying! Review the tutorials and try again.")

        print("\n" + "-"*70)
        print(f"Overall Stats: {self.score}/{self.total_questions} total correct")
        print("-"*70)

        input("\nPress Enter to return to menu...")

    def view_stats(self):
        """View overall quiz statistics"""
        print("\n" + "="*70)
        print("YOUR QUIZ STATISTICS")
        print("="*70 + "\n")

        if self.total_questions == 0:
            print("You haven't taken any quizzes yet!")
            print("\nStart with the Beginner Quiz to test your knowledge.")
        else:
            percentage = (self.score / self.total_questions * 100)
            print(f"Total Questions Answered: {self.total_questions}")
            print(f"Total Correct: {self.score}")
            print(f"Overall Accuracy: {percentage:.1f}%")
            print()

            if percentage >= 90:
                print("🏆 Master Level - You know Maschine inside and out!")
            elif percentage >= 75:
                print("⭐ Expert Level - Excellent knowledge!")
            elif percentage >= 60:
                print("👍 Proficient Level - Good understanding!")
            elif percentage >= 40:
                print("📖 Learning Level - Keep studying!")
            else:
                print("🌱 Beginner Level - Review the tutorials!")

        input("\nPress Enter to continue...")


def main():
    """Run the concept quiz"""
    quiz = ConceptQuiz()
    quiz.start()


if __name__ == "__main__":
    main()
