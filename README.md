# Maschine Master - Interactive Learning Game for Maschine MK3

An interactive learning game designed to teach the **mental models** and **workflows** of Native Instruments Maschine MK3. Master the concepts before touching the hardware!

## 🎯 What Is This?

This is NOT a hardware simulator or rhythm game. It's a **concept trainer** that teaches you how to THINK about Maschine:

- Learn the complete object hierarchy (Project → Group → Sound → Pattern → Scene)
- Understand how all the pieces fit together
- Practice real-world production workflows
- Test your knowledge with interactive quizzes
- Explore the system through visual representations

Perfect for new Maschine users or anyone struggling to understand the workflow!

## ✨ Features

### 📚 Mental Model Tutorial
- 7 comprehensive lessons covering all core concepts
- Learn Projects, Groups, Sounds, Patterns, Scenes, and the Arranger
- Understand the difference between Ideas View and Arranger View
- Built-in knowledge checks and explanations

### 🔍 Hierarchy Visualizer
- Interactive exploration of object relationships
- Visual tree representations
- Deep dive into each level (Project, Group, Sound, Pattern, Scene)
- See how objects relate and depend on each other

### 📝 Concept Quiz
- Multiple difficulty levels (Beginner, Intermediate, Advanced)
- 15+ questions testing your understanding
- Detailed explanations for each answer
- Track your progress and scores

### 🎮 Workflow Simulator
- 5 hands-on scenarios practicing real workflows
- Build a drum kit from scratch
- Create beat patterns
- Compose complete scenes
- Arrange a full song
- Set up multi-track productions

## 🖥️ System Requirements

**No hardware required!** This is a software-only learning tool.

- Python 3.8 or higher
- Works on Linux, macOS, and Windows
- Terminal/Command line interface

## 📦 Installation

```bash
# Clone the repository
git clone <repository-url>
cd applied_predictive_modelling

# Install dependencies
pip install -r requirements.txt

# Run the game
python src/main.py
```

## 🚀 Quick Start

```bash
# Simply run the main program
python src/main.py

# Or make it executable and run directly (Linux/macOS)
chmod +x src/main.py
./src/main.py
```

That's it! No hardware setup needed.

## 📚 Learning Modules

### 1. Mental Model Tutorial
**Duration:** ~45 minutes total

Comprehensive lessons covering:
- **Lesson 1**: Project Overview - The top-level container
- **Lesson 2**: Sound Fundamentals - Building blocks
- **Lesson 3**: Groups Explained - Organizing sounds
- **Lesson 4**: Patterns & Events - Creating sequences
- **Lesson 5**: Scenes - Combining patterns
- **Lesson 6**: Arranger Workflow - Building a song
- **Lesson 7**: Complete Hierarchy - Putting it all together

Each lesson includes detailed explanations, examples, and key insights.

### 2. Hierarchy Visualizer
**Duration:** ~20 minutes

Interactive explorer featuring:
- Complete hierarchy tree view
- Deep dives into each object level
- Visual relationships diagrams
- Object property inspection
- Pattern and envelope visualizations

### 3. Concept Quiz
**Duration:** ~15 minutes

Test your knowledge with:
- Beginner Quiz (5 questions)
- Intermediate Quiz (5 questions)
- Advanced Quiz (5 questions)
- Complete Quiz (all 15 questions)
- Random Quick Quiz option
- Progress tracking

### 4. Workflow Simulator
**Duration:** ~1 hour total

Practice real scenarios:
- **Scenario 1**: Build Your First Drum Kit (~10 min)
- **Scenario 2**: Create a Basic Beat Pattern (~10 min)
- **Scenario 3**: Compose a Complete Scene (~10 min)
- **Scenario 4**: Arrange a Full Song (~15 min)
- **Scenario 5**: Multi-Track Production Setup (~15 min)

## 🎓 Recommended Learning Path

Follow this sequence for optimal learning:

1. **Mental Model Tutorial** - Lessons 1-3 (15 min)
2. **Hierarchy Visualizer** - Project & Group levels (10 min)
3. **Mental Model Tutorial** - Lessons 4-5 (15 min)
4. **Workflow Simulator** - Scenarios 1-2 (20 min)
5. **Concept Quiz** - Beginner level (5 min)
6. **Mental Model Tutorial** - Lessons 6-7 (15 min)
7. **Workflow Simulator** - Scenarios 3-5 (30 min)
8. **Concept Quiz** - Complete quiz (10 min)

**Total time:** ~2 hours

## 🎮 In-Game Navigation

The game uses a simple menu-driven interface:
- Use number keys to select options
- Read explanations and examples
- Press Enter to continue through lessons
- Answer quiz questions with letter keys (A/B/C/D)
- Follow step-by-step instructions in scenarios

## 📁 Project Structure

```
applied_predictive_modelling/
├── src/
│   ├── main.py                         # Main game launcher
│   ├── mk3_basics/                     # Core object models
│   │   ├── __init__.py
│   │   ├── project.py                  # Project class
│   │   ├── group.py                    # Group class
│   │   ├── sound.py                    # Sound class
│   │   ├── pattern.py                  # Pattern class
│   │   └── scene.py                    # Scene class
│   └── tutorials/                      # Learning modules
│       ├── __init__.py
│       ├── mental_model.py             # Mental model tutorial
│       ├── hierarchy_visualizer.py     # Interactive visualizer
│       ├── concept_quiz.py             # Quiz system
│       └── workflow_simulator.py       # Scenario simulator
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

## 🧠 Key Concepts You'll Learn

### The Object Hierarchy
```
PROJECT (Top level - complete song)
│
├── GROUPS [A-H] (8 groups)
│   │
│   ├── SOUNDS [1-16] (mapped to 16 pads)
│   │   └── Properties (volume, pitch, effects, envelope)
│   │
│   └── PATTERNS (sequences)
│       └── EVENTS (individual note hits)
│
├── SCENES (combinations of patterns)
│   └── Pattern assignments for each group
│
└── ARRANGER
    └── SECTIONS (scene references on timeline)
```

### The Two Views
- **Ideas View**: For creating and experimenting (no timeline)
- **Arranger View**: For arranging and finalizing (timeline-based)

### Key Relationships
- 16 Pads → 16 Sounds per Group
- Patterns belong to Groups
- Scenes reference Patterns
- Sections reference Scenes

## 💡 Why Learn This Way?

Many Maschine users struggle because they jump into the hardware without understanding:
- How Sounds, Patterns, and Scenes relate
- The difference between Groups and Patterns
- When to use Ideas View vs Arranger View
- How the object hierarchy works

This game teaches you to **think like Maschine thinks**. Once you understand the mental model, the hardware makes perfect sense!

## 🎯 Who Is This For?

- **New Maschine MK3 users** wanting to understand the workflow
- **Existing users** who feel confused about the organization
- **Music educators** teaching production concepts
- **Anyone** preparing to buy Maschine and wanting to learn first

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional quiz questions
- More workflow scenarios
- Visual enhancements
- Additional tutorials

Please feel free to submit pull requests or open issues.

## 📄 License

MIT License

## 🙏 Acknowledgments

Built for the Native Instruments Maschine MK3 community. This is an educational tool and is not affiliated with or endorsed by Native Instruments.

## 📞 Support

If you find this helpful, star the repo and share it with others learning Maschine!

---

**Ready to master the MK3 mental model? Run `python src/main.py` and start learning!** 🚀
