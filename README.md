# 🚀 Project Management CLI Tool

A command-line interface application for managing users, projects, and tasks. Built with Python, featuring object-oriented design, file persistence, and a beautiful terminal interface.

## ✨ Features

- **User Management**: Create and manage users with email validation
- **Project Management**: Create projects with owners, descriptions, and due dates
- **Task Management**: Add tasks to projects, assign to users, track status
- **Rich Terminal Interface**: Beautiful tables and colored output using Rich library
- **Data Persistence**: All data saved to JSON files automatically
- **Search & Filter**: Search projects, filter by user or project
- **Relationships**: 
  - One-to-Many: Users → Projects
  - One-to-Many: Projects → Tasks
  - Many-to-Many: Projects ↔ Contributors

## 📋 Requirements

- Python 3.7+
- pip

## 🔧 Installation

1. Clone the repository:
```bash
git clone 
cd project-management-cli
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### User Commands

**Add a new user:**
```bash
python main.py add-user --name "Alice" --email "alice@example.com"
```

**List all users:**
```bash
python main.py list-users
```

### Project Commands

**Add a new project:**
```bash
python main.py add-project --user "Alice" --title "CLI Tool" --description "Build a project management CLI" --due-date "2024-12-31"
```

**List all projects:**
```bash
python main.py list-projects
```

**List projects for a specific user:**
```bash
python main.py list-projects --user "Alice"
```

**Show project details:**
```bash
python main.py show-project --title "CLI Tool"
```

**Search projects:**
```bash
python main.py search-projects --keyword "CLI"
```

**Add a contributor to a project:**
```bash
python main.py add-contributor --project "CLI Tool" --user "Bob"
```

### Task Commands

**Add a new task:**
```bash
python main.py add-task --project "CLI Tool" --title "Write unit tests"
```

**Add a task with assignment:**
```bash
python main.py add-task --project "CLI Tool" --title "Write documentation" --assigned-to "Alice"
```

**List all tasks:**
```bash
python main.py list-tasks
```

**List tasks for a specific project:**
```bash
python main.py list-tasks --project "CLI Tool"
```

**Start a task (mark as in progress):**
```bash
python main.py start-task --title "Write unit tests"
```

**Complete a task:**
```bash
python main.py complete-task --title "Write unit tests"
```

**Update task status:**
```bash
python main.py update-task-status --title "Write tests" --status "in_progress"
```

## 📁 Project Structure
```
project-management-cli/
├── main.py                 # CLI entry point
├── models/                 # Data models
│   ├── __init__.py
│   ├── user.py            # User model
│   ├── project.py         # Project model
│   └── task.py            # Task model
├── utils/                  # Utility functions
│   ├── __init__.py
│   ├── file_manager.py    # File I/O operations
│   └── validators.py      # Input validation
├── data/                   # JSON data files (auto-generated)
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── tests/                  # Unit tests
│   ├── __init__.py
│   ├── test_user.py
│   ├── test_project.py
│   └── test_task.py
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🧪 Running Tests

Run all tests:
```bash
pytest tests/ -v
```

Run specific test file:
```bash
pytest tests/test_user.py -v
```

Run with coverage:
```bash
pytest tests/ --cov=models --cov=utils -v
```

## 💾 Data Persistence

All data is automatically saved to JSON files in the `data/` directory:
- `users.json` - User data
- `projects.json` - Project data
- `tasks.json` - Task data

Data is loaded automatically when the CLI starts and saved after every modification.

## 🎨 Object-Oriented Design

### Classes

**User**
- Properties: id, name, email, projects, created_at
- Methods: add_project(), remove_project(), to_dict(), from_dict()
- Class methods: get_by_id(), get_by_name(), get_all()

**Project**
- Properties: id, title, description, due_date, owner, tasks, contributors, status
- Methods: add_task(), remove_task(), add_contributor(), get_completion_percentage()
- Class methods: get_by_id(), get_by_title(), get_all()

**Task**
- Properties: id, title, status, assigned_to, project, created_at, completed_at
- Methods: complete(), start(), to_dict(), from_dict()
- Class methods: get_by_id(), get_by_title(), get_all()

### Relationships

- **User → Projects**: One-to-Many (one user can own multiple projects)
- **Project → Tasks**: One-to-Many (one project can have multiple tasks)
- **Project ↔ Contributors**: Many-to-Many (projects can have multiple contributors, users can contribute to multiple projects)

## 🐛 Known Issues

None at this time. Please report issues on GitHub.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request


## 👥 Author

Shobinn Clark - Flatiron School

## 🙏 Acknowledgments

- Built as part of Flatiron School's Python CLI Tool Summative Lab
- Uses the [Rich](https://github.com/Textualize/rich) library for beautiful terminal output
```

## **.gitignore**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# Data files (optional - remove if you want to track data)
data/*.json

# OS
.DS_Store
Thumbs.db
```

## **data/.gitkeep**
```
# This file ensures the data directory is tracked by git
# The directory is needed for the application to save data files