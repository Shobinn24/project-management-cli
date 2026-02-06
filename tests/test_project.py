"""Unit tests for Project model."""
import pytest
from models import User, Project, Task


@pytest.fixture(autouse=True)
def clear_data():
    """Clear all data before and after each test."""
    User.clear_all()
    Project.clear_all()
    Task.clear_all()
    yield
    User.clear_all()
    Project.clear_all()
    Task.clear_all()


def test_project_creation():
    """Test creating a new project."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", "Build a CLI", owner=user)
    
    assert project.title == "CLI Tool"
    assert project.description == "Build a CLI"
    assert project.owner == user
    assert project.id == 1
    assert len(project.tasks) == 0


def test_project_validation():
    """Test project input validation."""
    with pytest.raises(ValueError):
        Project("")  # Empty title


def test_project_property_setters():
    """Test project property setters."""
    project = Project("CLI Tool")
    
    project.title = "New Title"
    assert project.title == "New Title"
    
    project.description = "New description"
    assert project.description == "New description"
    
    project.due_date = "2024-12-31"
    assert project.due_date == "2024-12-31"
    
    project.status = "completed"
    assert project.status == "completed"
    
    with pytest.raises(ValueError):
        project.status = "invalid"  # Invalid status


def test_add_task_to_project():
    """Test adding a task to a project."""
    project = Project("CLI Tool")
    task = Task("Write tests", project=project)
    
    assert len(project.tasks) == 1
    assert project.tasks[0] == task


def test_remove_task_from_project():
    """Test removing a task from a project."""
    project = Project("CLI Tool")
    task = Task("Write tests", project=project)
    
    result = project.remove_task(task)
    assert result is True
    assert len(project.tasks) == 0


def test_add_contributor():
    """Test adding a contributor to a project."""
    user1 = User("Alice", "alice@example.com")
    user2 = User("Bob", "bob@example.com")
    project = Project("CLI Tool", owner=user1)
    
    project.add_contributor(user2)
    assert len(project.contributors) == 1
    assert user2 in project.contributors


def test_get_task_by_title():
    """Test finding a task by title."""
    project = Project("CLI Tool")
    task = Task("Write tests", project=project)
    
    found = project.get_task_by_title("Write tests")
    assert found == task
    
    found = project.get_task_by_title("write tests")  # Case insensitive
    assert found == task
    
    assert project.get_task_by_title("Nonexistent") is None


def test_get_completion_percentage():
    """Test calculating project completion percentage."""
    project = Project("CLI Tool")
    task1 = Task("Task 1", project=project)
    task2 = Task("Task 2", project=project)
    task3 = Task("Task 3", project=project)
    
    assert project.get_completion_percentage() == 0.0
    
    task1.complete()
    assert project.get_completion_percentage() == pytest.approx(33.33, 0.1)
    
    task2.complete()
    assert project.get_completion_percentage() == pytest.approx(66.67, 0.1)
    
    task3.complete()
    assert project.get_completion_percentage() == 100.0


def test_get_project_by_id():
    """Test retrieving a project by ID."""
    project = Project("CLI Tool")
    found = Project.get_by_id(project.id)
    assert found == project


def test_get_project_by_title():
    """Test retrieving a project by title."""
    project = Project("CLI Tool")
    found = Project.get_by_title("CLI Tool")
    assert found == project
    
    found = Project.get_by_title("cli tool")  # Case insensitive
    assert found == project


def test_project_to_dict():
    """Test converting project to dictionary."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", "Build a CLI", owner=user)
    task = Task("Write tests", project=project)
    
    project_dict = project.to_dict()
    assert project_dict["title"] == "CLI Tool"
    assert project_dict["description"] == "Build a CLI"
    assert project_dict["owner_id"] == user.id
    assert len(project_dict["task_ids"]) == 1


def test_project_from_dict():
    """Test creating project from dictionary."""
    data = {
        "id": 5,
        "title": "CLI Tool",
        "description": "Build a CLI",
        "due_date": "2024-12-31",
        "status": "active"
    }
    
    project = Project.from_dict(data)
    assert project.id == 5
    assert project.title == "CLI Tool"
    assert project.description == "Build a CLI"